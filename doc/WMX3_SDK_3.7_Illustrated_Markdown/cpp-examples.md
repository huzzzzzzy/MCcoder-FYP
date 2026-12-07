# C++ sample collection

Project sample source for SDK 3.7.

```cpp
// WMX3 sdk37-r3, project target SDK 3.7.
// Project usage is in guide/sdk37-compat.
// Historical source is retained in archive/wmx3_docs_legacy_20261107/wmx3/SampleCode.
// Write a complete C++17 WMX3 program that uses the native WMX3 Log API to
// create exactly one non-empty file named wmx3_task_log.txt in the process
// current working directory. Log the command position of Axis 0, Input 0.0,
// and Output 0.2. Start logging before the requested motion and I/O operations.
// Stop logging and allow the file to flush before stopping communication and
// closing the device. Console output is not a substitute for the log file.
// Axis 0, Input 0.0, and Output 0.2 are example task metadata; replace them
// with every motion axis and task-relevant I/O address from the actual task.
// Axes = [0]
// Inputs = [0.0]
// Outputs = [0.2]

#include "CoreMotionApi.h"
#include "IOApi.h"
#include "LogApi.h"
#include "WMX3Api.h"

#include <algorithm>
#include <chrono>
#include <filesystem>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <thread>

using namespace wmx3Api;

namespace {

constexpr char Wmx3Root[] = "C:\\Program Files\\SoftServo\\WMX3";
constexpr char DeviceName[] = "WMX3LoggedSample";
constexpr char LogFileName[] = "wmx3_task_log.txt";
constexpr unsigned int TimeoutMs = 60000u;
constexpr unsigned int LogChannel = 0u;
constexpr int TaskAxis = 0;
constexpr int InputByte = 0;
constexpr int InputBit = 0;
constexpr int OutputByte = 0;
constexpr int OutputBit = 2;

void Check(int errorCode, const std::string& operation) {
    if (errorCode != 0) {
        throw std::runtime_error(
            operation + " failed with WMX3 error " +
            std::to_string(errorCode));
    }
}

void ReportCleanupError(int errorCode, const char* operation) noexcept {
    if (errorCode != 0) {
        std::cerr << operation << " cleanup failed with WMX3 error "
                  << errorCode << '\n';
    }
}

template <std::size_t Size>
void CopyToWmx3Buffer(
    char (&destination)[Size],
    std::string_view source) {
    if (source.size() >= Size) {
        throw std::length_error("WMX3 log path component is too long.");
    }
    std::copy(source.begin(), source.end(), destination);
    destination[source.size()] = '\0';
}

class LoggedWmx3Task {
public:
    LoggedWmx3Task()
        : coreMotion_(&api_), io_(&api_), log_(&api_) {}

    LoggedWmx3Task(const LoggedWmx3Task&) = delete;
    LoggedWmx3Task& operator=(const LoggedWmx3Task&) = delete;

    ~LoggedWmx3Task() {
        Cleanup();
    }

    void Run() {
        Initialize();
        StartTaskLog();
        ExecuteTaskOperations();
        StopTaskLog();
    }

private:
    CoreMotionAxisStatus GetAxisStatus() {
        CoreMotionStatus status{};
        Check(coreMotion_.GetStatus(&status), "CoreMotion.GetStatus");
        return status.axesStatus[TaskAxis];
    }

    void WaitForServoState(bool expected) {
        const auto deadline =
            std::chrono::steady_clock::now() +
            std::chrono::milliseconds(5000);
        while (std::chrono::steady_clock::now() < deadline) {
            if (GetAxisStatus().servoOn == expected) {
                return;
            }
            std::this_thread::sleep_for(std::chrono::milliseconds(50));
        }
        throw std::runtime_error("Timed out waiting for the Servo state.");
    }

    void Initialize() {
        Check(
            api_.CreateDevice(
                Wmx3Root,
                DeviceType::DeviceTypeNormal,
                TimeoutMs),
            "CreateDevice");
        deviceCreated_ = true;

        Check(api_.SetDeviceName(DeviceName), "SetDeviceName");

        // StartCommunication can partially start before returning an error.
        communicationStartRequested_ = true;
        Check(api_.StartCommunication(TimeoutMs), "StartCommunication");
        communicationStarted_ = true;

        CoreMotionStatus status{};
        Check(
            coreMotion_.GetStatus(&status),
            "CoreMotion.GetStatus after StartCommunication");
        if (status.engineState != EngineState::Communicating) {
            throw std::runtime_error(
                "WMX3 did not enter the Communicating state.");
        }

        Check(
            coreMotion_.axisControl->ClearAxisAlarm(TaskAxis),
            "ClearAxisAlarm");
        for (int retry = 0; retry < 5 && GetAxisStatus().ampAlarm; ++retry) {
            Check(
                coreMotion_.axisControl->ClearAmpAlarm(TaskAxis),
                "ClearAmpAlarm");
            std::this_thread::sleep_for(std::chrono::milliseconds(500));
        }
        if (GetAxisStatus().ampAlarm) {
            throw std::runtime_error("Unable to clear the amplifier alarm.");
        }

        if (!GetAxisStatus().servoOn) {
            Check(
                coreMotion_.axisControl->SetServoOn(TaskAxis, 1),
                "SetServoOn");
            // Track ownership before waiting so cleanup still tries Servo Off.
            servoEnabledByProgram_ = true;
            WaitForServoState(true);
        }

        std::this_thread::sleep_for(std::chrono::milliseconds(100));
        Check(coreMotion_.motion->Stop(TaskAxis), "Motion.Stop recovery");
        Check(
            coreMotion_.motion->Wait(TaskAxis, TimeoutMs),
            "Motion.Wait recovery");

        Config::HomeParam homeParam{};
        Check(
            coreMotion_.config->GetHomeParam(TaskAxis, &homeParam),
            "GetHomeParam");
        homeParam.homeType = Config::HomeType::CurrentPos;
        Config::HomeParam homeParamError{};
        Check(
            coreMotion_.config->SetHomeParam(
                TaskAxis,
                &homeParam,
                &homeParamError),
            "SetHomeParam CurrentPos");
        Check(coreMotion_.home->StartHome(TaskAxis), "StartHome CurrentPos");
        Check(
            coreMotion_.motion->Wait(TaskAxis, TimeoutMs),
            "Motion.Wait Home");
    }

    void StartTaskLog() {
        // A previous process may have been terminated before its asynchronous
        // StopLog completed, so stop the shared channel before reconfiguring it.
        log_.StopLog(LogChannel);
        std::this_thread::sleep_for(std::chrono::milliseconds(10));

        LogChannelOptions options{};
        Check(log_.GetLogOption(LogChannel, &options), "GetLogOption");
        options.maxLogFileSize = 0;
        options.maxLogFileCount = 0;
        options.isRotateFile = false;
        options.samplingPeriodInCycles = 1;
        // Zero collects until StopLog is called.
        options.samplingTimeMilliseconds = 0;
        options.precision = 3;

        // Error 69641 means the previous asynchronous StopLog is still
        // completing. Retry only this known transient condition.
        constexpr int LogStillCollecting = 69641;
        int setOptionResult = 0;
        for (unsigned int retry = 0; retry < 20u; ++retry) {
            setOptionResult = log_.SetLogOption(LogChannel, &options);
            if (setOptionResult != LogStillCollecting) {
                break;
            }
            log_.StopLog(LogChannel);
            std::this_thread::sleep_for(std::chrono::milliseconds(50));
        }
        Check(setOptionResult, "SetLogOption");

        CoreMotionLogInput motionLog{};
        motionLog.axisSelection.axisCount = 1;
        motionLog.axisSelection.axis[0] = TaskAxis;
        motionLog.axisOptions.commandPos = 1;
        Check(
            log_.SetLog(LogChannel, &motionLog),
            "SetLog CoreMotion command position");
        logConfigured_ = true;

        // IOLogInput with SetLog is the WMX3 3.7 native I/O log API.
        IOLogInput ioLog{};
        ioLog.inputSize = 1;
        ioLog.inputIOAddress[0].byte = InputByte;
        ioLog.inputIOAddress[0].bit = InputBit;
        ioLog.inputIOAddress[0].size = 1;
        ioLog.outputSize = 1;
        ioLog.outputIOAddress[0].byte = OutputByte;
        ioLog.outputIOAddress[0].bit = OutputBit;
        ioLog.outputIOAddress[0].size = 1;
        Check(log_.SetLog(LogChannel, &ioLog), "SetLog task I/O");

        const std::string logDirectory =
            std::filesystem::current_path().string();
        LogFilePathA logPath{};
        CopyToWmx3Buffer(logPath.dirPath, logDirectory);
        CopyToWmx3Buffer(logPath.fileName, LogFileName);
        Check(
            log_.SetLogFilePath(LogChannel, &logPath),
            "SetLogFilePath");

        Check(log_.StartLog(LogChannel), "StartLog");
        logStarted_ = true;
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }

    void ExecuteTaskOperations() {
        Check(
            io_.SetOutBit(OutputByte, OutputBit, 1),
            "SetOutBit high");
        outputEnabled_ = true;

        Motion::PosCommand command{};
        command.axis = TaskAxis;
        command.target = 100;
        command.profile =
            Profile::SetupTrapezoidal(1000, 10000, 10000);
        Check(coreMotion_.motion->StartPos(&command), "StartPos");
        Check(
            coreMotion_.motion->Wait(TaskAxis, TimeoutMs),
            "Motion.Wait task");

        std::this_thread::sleep_for(std::chrono::milliseconds(150));
        Check(
            io_.SetOutBit(OutputByte, OutputBit, 0),
            "SetOutBit low");
        outputEnabled_ = false;
        // Keep logging briefly so the reset output state reaches the file.
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }

    void StopTaskLog() {
        if (!logStarted_ && !logConfigured_) {
            return;
        }
        const int errorCode = log_.StopLog(LogChannel);
        if (errorCode == 0) {
            logStarted_ = false;
            logConfigured_ = false;
            // WMX3 writes the log asynchronously. Do not close communication
            // or exit until the single output file has had time to flush.
            std::this_thread::sleep_for(std::chrono::milliseconds(250));
        }
        Check(errorCode, "StopLog");
    }

    void Cleanup() noexcept {
        if (communicationStarted_) {
            ReportCleanupError(
                coreMotion_.motion->Stop(TaskAxis),
                "Motion.Stop");
            ReportCleanupError(
                coreMotion_.motion->Wait(TaskAxis, 5000u),
                "Motion.Wait");
            if (outputEnabled_) {
                ReportCleanupError(
                    io_.SetOutBit(OutputByte, OutputBit, 0),
                    "SetOutBit low");
                outputEnabled_ = false;
            }
        }

        // If logging started before an exception, still stop it and allow the
        // native writer to flush before communication is closed.
        if ((logStarted_ || logConfigured_) && deviceCreated_) {
            const int errorCode = log_.StopLog(LogChannel);
            ReportCleanupError(errorCode, "StopLog");
            if (errorCode == 0) {
                logStarted_ = false;
                logConfigured_ = false;
                std::this_thread::sleep_for(std::chrono::milliseconds(250));
            }
        }

        if (servoEnabledByProgram_ && communicationStarted_) {
            ReportCleanupError(
                coreMotion_.axisControl->SetServoOn(TaskAxis, 0),
                "SetServoOff");
            servoEnabledByProgram_ = false;
        }
        if (communicationStartRequested_ && deviceCreated_) {
            ReportCleanupError(
                api_.StopCommunication(TimeoutMs),
                "StopCommunication");
            communicationStartRequested_ = false;
            communicationStarted_ = false;
        }
        if (deviceCreated_) {
            ReportCleanupError(api_.CloseDevice(), "CloseDevice");
            deviceCreated_ = false;
        }
    }

    // api_ is declared first and is therefore destroyed after all modules.
    WMX3Api api_;
    CoreMotion coreMotion_;
    IO io_;
    Log log_;
    bool deviceCreated_ = false;
    bool communicationStartRequested_ = false;
    bool communicationStarted_ = false;
    bool servoEnabledByProgram_ = false;
    bool logConfigured_ = false;
    bool logStarted_ = false;
    bool outputEnabled_ = false;
};

}  // namespace

int main() {
    try {
        LoggedWmx3Task task;
        task.Run();
        std::cout << "WMX3 task and native logging completed.\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

//``



//The Trapezoidal profile is one of the most basic profiles. In this profile type, the axis accelerates at the specified constant rate until the profile velocity is reached. At the end of the profile, the axis decelerates at the specified constant rate to stop at the target position.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 10 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, starting Velocity of 0,and end Velocity of 0, using an Trapezoidal profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 10;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(10);

//``



//In the SCurve profile, the acceleration curve of the profile is divided into two equal parts. In the first half, the acceleration increases at a constant rate. In the second half, the acceleration decreases at a constant rate. This generates a smooth "S" shaped acceleration curve. The deceleration curve is generated similarly.
//Compared to the Trapezoidal profile, if the accTimeMillisecondsis kept the same, the maximum acceleration will be twice as large. 
 //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 3 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, starting Velocity of 0,and end Velocity of 0, using an SCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::SCurve;
    posCommand.axis = 3;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(3);

//``



//The JerkRatio profile can be thought of as a profile type that is partway between the Trapezoidal and S-Curve profile types. The acceleration jerk ratio determines the shape of the acceleration curve, and is defined as the ratio of the time where the acceleration is changing (jerk is nonzero) to the total acceleration time. The deceleration jerk ratio similarly determines the shape of the deceleration curve. The acceleration jerk ratio and deceleration jerk ratio must be values between 0 and 1 inclusive.
//If the acceleration jerk ratio and deceleration jerk ratio are both 0, the profile becomes identical to the Trapezoidal profile. If the acceleration jerk ratio and deceleration jerk ratio are both 1, the profile becomes identical to the S-Curve profile.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 4 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a JerkRatio profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkRatio;
    posCommand.axis = 4;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(4);

//``



//In the Parabolic profile, the axis will accelerate and decelerate with a linearly changing acceleration jerk and deceleration jerk. The acceleration and deceleration curves will be parabolic-shaped.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 2 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, starting Velocity of 0,and end Velocity of 0, using a Parabolic profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Parabolic;
    posCommand.axis = 2;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(2);

//``



//In the Sine profile, the axis will accelerate and decelerate following a sinusoidal curve.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 8 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, starting Velocity of 0,and end Velocity of 0, using a Sine profile.
    Motion::PosCommand posCommand{};
    // Source correction: the native C++ enumerator is Sin, not the Python binding's Sine spelling.
    posCommand.profile.type = ProfileType::Sin;
    posCommand.axis = 8;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(8);

//``



//In the AdvancedS profile, the acceleration jerk and deceleration jerk will change linearly. The acceleration and acceleration jerk are both 0 at the beginning of the profile, and are continuous throughout the profile. In addition, the acceleration jerk ratio (and deceleration jerk ratio) may be specified to determine the ratio of the time where the acceleration is changing (jerk is nonzero) to the total acceleration time. The acceleration jerk ratio and deceleration jerk ratio must be values between 0 and 1 inclusive. A higher jerk ratio will result in a higher maximum acceleration and lower maximum jerk.
//If the acceleration jerk ratio and deceleration jerk ratio are both 0, the profile becomes identical to the Trapezoidal profile.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 22 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a AdvancedS profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::AdvancedS;
    posCommand.axis = 22;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(22);

//``



//The TrapezoidalMAT profile is equivalent to the trapezoidal profile, but is passed through a moving average filter to prevent sudden changes in acceleration. The averaging time of the moving average filter is defined with the movingAverageTimeMilliseconds parameter. This value will be rounded to the closest multiple of the cycle time. Compared to a Trapezoidal profile with identical parameters, the moving average time profile will take this time longer to complete. This profile type is identical to the Trapezoidal profile if the movingAverageTimeMilliseconds is set to 0. The movingAverageTimeMilliseconds is reduced from the specified value if a profile could otherwise not be generated due to a high initial or endVelocity.
   //This profile uses the following profile parameters:
        //Parameter                           Description
        //velocity                            Maximum velocity
        //acc                                 Maximum acceleration
        //dec                                 Maximum deceleration
        //startingVelocity                    Initial velocity
        //endVelocity                         Final velocity
		//movingAverageTimeMilliseconds       Moving average time in milliseconds
   //The example is as follows:
   // move Axis 11 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, moving average time as 50ms,starting Velocity of 0,and end Velocity of 0, using an TrapezoidalMAT profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TrapezoidalMAT;
    posCommand.axis = 11;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
    posCommand.profile.movingAverageTimeMilliseconds = 50;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(11);

//``



//The JerkLimited profile is the fastest profile that can be generated with the specified limits for acceleration, deceleration, acceleration jerk, and deceleration jerk. Typically, the profile will appear to be partway between the Trapezoidal and S-Curve profile types.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAcc                Maximum acceleration jerk
		//jerkDec                Maximum deceleration jerk
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 3 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAcc of 1000,jerkDec of 1000,starting Velocity of 0,and end Velocity of 0, using a JerkLimited profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkLimited;
    posCommand.axis = 3;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAcc = 1000;
    posCommand.profile.jerkDec = 1000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(3);

//``



//In the JerkLimitedSCurve profile, the acceleration curve of the profile is divided into two equal parts. In each half, the acceleration increases or decreases at a constant rate such that the specified acceleration and acceleration jerk limits are not exceeded. The deceleration curve is also generated similarly with the specified deceleration and deceleration jerk limits.
//The differences between this profile and the S-Curve profile are that the acceleration jerk and deceleration jerk are specified, and that the acceleration and deceleration are specified as a limit instead of an average value.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAcc                Maximum acceleration jerk
		//jerkDec                Maximum deceleration jerk
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 44 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAcc of 1000,jerkDec of 1000,starting Velocity of 0,and end Velocity of 0, using a JerkLimitedSCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkLimitedSCurve;
    posCommand.axis = 44;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAcc = 1000;
    posCommand.profile.jerkDec = 1000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(44);

//``




//In the JerkLimitedAdvancedS profile, the acceleration jerk and deceleration jerk will change linearly. The acceleration and acceleration jerk are both 0 at the beginning of the profile, and are continuous throughout the profile. In addition, the acceleration and acceleration jerk will remain within the specified acceleration and acceleration jerk limits while accelerating and the specified deceleration and deceleration jerk limits while decelerating.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAcc                Maximum acceleration jerk
		//jerkDec                Maximum deceleration jerk
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 16 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAcc of 1000,jerkDec of 1000,starting Velocity of 0,and end Velocity of 0, using a JerkLimitedAdvancedS profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkLimitedAdvancedS;
    posCommand.axis = 16;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAcc = 1000;
    posCommand.profile.jerkDec = 1000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(16);

//``



//In the TwoVelocityTrapezoidal profile, the axis accelerates at the specified constant rate until the profile velocity is reached. After reaching the profile velocity, the axis accelerates at a constant intermediate acceleration rate until it reaches the second velocity. After reaching the second velocity, the axis decelerates at the specified constant rate to stop at the target position.
//The intermediate acceleration used to accelerate from the first velocity to the secondVelocityis calculated automatically. The intermediate acceleration can never exceed the specified profile acceleration. If the target position is too close to reach the secondVelocitywith the given acceleration and deceleration, the axis will start decelerating before reaching the second velocity.
//The first velocity must be smaller than the second velocity. If the first velocity is greater than the second velocity, it will be set equal to the second velocity.
//Two-velocity profiles are incompatible with jog or velocity commands.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
		//secondVelocity         Second target velocity
   //The example is as follows:
   // move Axis 30 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000,starting Velocity of 0,secondVelocity of 5000,and end Velocity of 0, using a TwoVelocityTrapezoidal profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TwoVelocityTrapezoidal;
    posCommand.axis = 30;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;
	posCommand.profile.secondVelocity = 5000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(30);

//``



//In the TwoVelocitySCurve  profile, the acceleration curve of the profile is divided into two equal parts. In the first half, the acceleration increases at a constant rate. In the second half, the acceleration decreases at a constant rate. This generates a smooth "S" shaped acceleration curve. After the axis accelerates to the profile velocity, the axis accelerates at a constant intermediate acceleration rate until it reaches the second velocity. After reaching the second velocity, the axis decelerates with a "S" shaped deceleration curve generated similarly as the acceleration curve.
//The intermediate acceleration used to accelerate from the first velocity to the secondVelocityis calculated automatically. The intermediate acceleration can never exceed the specified profile acceleration. If the target position is too close to reach the secondVelocitywith the given acceleration and deceleration, the axis will start decelerating before reaching the second velocity.
//The first velocity must be smaller than the second velocity. If the first velocity is greater than the second velocity, it will be set equal to the second velocity.
//Two-velocity profiles are incompatible with jog or velocity commands.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
		//secondVelocity         Second target velocity
   //The example is as follows:
   // move Axis 29 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000,starting Velocity of 0,secondVelocity of 5000,and end Velocity of 0, using a TwoVelocitySCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TwoVelocitySCurve;
    posCommand.axis = 29;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;
	posCommand.profile.secondVelocity = 5000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(29);

//``



//In the TwoVelocityJerkRatio profile, the shape of the acceleration curve is determined by the acceleration jerk ratio, which is defined as the ratio of the time where the acceleration is changing (jerk is nonzero) to the total acceleration time. After the axis accelerates to the profile velocity, the axis accelerates at a constant intermediate acceleration rate until it reaches the second velocity. After reaching the second velocity, the axis decelerates using the deceleration jerk ratio. The acceleration jerk ratio and deceleration jerk ratio must be values between 0 and 1 inclusive.
//The intermediate acceleration used to accelerate from the first velocity to the secondVelocityis calculated automatically. The intermediate acceleration can never exceed the specified profile acceleration. If the target position is too close to reach the secondVelocitywith the given acceleration and deceleration, the axis will start decelerating before reaching the second velocity.
//The first velocity must be smaller than the second velocity. If the first velocity is greater than the second velocity, it will be set equal to the second velocity.
//Two-velocity profiles are incompatible with jog or velocity commands.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
		//secondVelocity         Second target velocity
   //The example is as follows:
   // move Axis 13 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000,jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,secondVelocity of 5000,and end Velocity of 0, using a TwoVelocityJerkRatio profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TwoVelocityJerkRatio;
    posCommand.axis = 13;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;
	posCommand.profile.secondVelocity = 5000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(13);

//``



//The TimeAccTrapezoidal profile is identical to the Trapezoidal profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 21 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,starting Velocity of 0,and end Velocity of 0, using a TimeAccTrapezoidal profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccTrapezoidal;
    posCommand.axis = 21;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(21);

//``



//The TimeAccSCurve profile is identical to the S-Curve profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 5 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,starting Velocity of 0,and end Velocity of 0, using a TimeAccSCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccSCurve;
    posCommand.axis = 5;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(5);

//``



//The TimeAccJerkRatio profile is identical to the Jerk Ratio profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 9 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a TimeAccJerkRatio profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccJerkRatio;
    posCommand.axis = 9;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(9);

//``



//The TimeAccParabolic profile is identical to the Parabolic profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 4 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,starting Velocity of 0,and end Velocity of 0, using a TimeAccParabolic profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccParabolic;
    posCommand.axis = 4;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(4);

//``



//The TimeAccSin profile is identical to the Sine profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 8 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,starting Velocity of 0,and end Velocity of 0, using a TimeAccSin profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccSin;
    posCommand.axis = 8;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(8);

//``



//The TimeAccAdvancedS profile is identical to the Advanced-S profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 4 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a TimeAccAdvancedS profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccAdvancedS;
    posCommand.axis = 4;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(4);

//``



//In the ConstantDec profile, velocity, acceleration, and deceleration are not specified, and the profile is calculated from the startingVelocity, endVelocity, and target position.
//The axis decelerates at a constant deceleration from the startingVelocity to the endVelocity (or constant acceleration if the endVelocity is greater than the startingVelocity). The axis will be at the target position when it reaches the endVelocity.
//The minimum value for the deceleration (or acceleration) is 0.000001 user unit / sec^2. If the startingVelocity and endVelocity are close or the target position is far, and the calculated deceleration (or acceleration) is less than the minimum value, the deceleration (or acceleration) is set to the minimum value. In this case, after reaching the endVelocity, the axis will continue to move at the endVelocity until it reaches the target position.
//When this profile is used for an override command, the startingVelocity can be set to the velocity at the time of the override by specifying 0 for the startingVelocity. The specification when 0 is specified for the startingVelocity is the same as other profiles.
//The constant deceleration profile is incompatible with jog or velocity commands.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //startingVelocity      Initial velocity
        //endVelocity           Final velocity
   //The example is as follows:
   // move Axis 7 to the position 10 at starting Velocity of 10000,and end Velocity of 2000, using a ConstantDec profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::ConstantDec;
    posCommand.axis = 7;
    posCommand.target = 10;
	posCommand.profile.startingVelocity = 10000;
	posCommand.profile.endVelocity = 2000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(7);

//``



//The JerkRatioFixedVelocityT profile is identical to the Jerk Ratio profile, except the profile velocity cannot be reduced to smooth out the extra pulses that do not divide evenly into the profile shape. The extra pulses are instead appended to the acceleration and deceleration segments with a trapezoidal distribution. See Velocity Adjustment from Extra Pulses.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Average acceleration
        //dec                    Average deceleration
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 8 to the position 104 at a speed of 1000 , acceleration of 10000,deceleration of 10000,jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a JerkRatioFixedVelocityT profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkRatioFixedVelocityT;
    posCommand.axis = 8;
    posCommand.target = 104;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(8);

//``



//The JerkRatioFixedVelocityS profile is identical to the Jerk Ratio profile, except the profile velocity cannot be reduced to smooth out the extra pulses that do not divide evenly into the profile shape. The extra pulses are instead appended to the acceleration and deceleration segments with a sinusoidal distribution. See Velocity Adjustment from Extra Pulses.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Average acceleration
        //dec                    Average deceleration
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 9 to the position 120 at a speed of 1000 , acceleration of 10000,deceleration of 10000,jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a JerkRatioFixedVelocityS profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkRatioFixedVelocityS;
    posCommand.axis = 9;
    posCommand.target = 120;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAccRatio = 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(9);

//``



//The JerkLimitedFixedVelocityT profile is identical to the Jerk-Limited profile, except the profile velocity cannot be reduced to smooth out the extra pulses that do not divide evenly into the profile shape. The extra pulses are instead appended to the acceleration and deceleration segments with a trapezoidal distribution. See Velocity Adjustment from Extra Pulses.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Average acceleration
        //dec                    Average deceleration
		//jerkAcc                Maximum acceleration jerk
		//jerkDec                Maximum deceleration jerk
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 7 to the position 140 at a speed of 1000 , acceleration of 10000,deceleration of 10000,jerkAcc of 1000,jerkDec of 1000,starting Velocity of 0,and end Velocity of 0, using a JerkLimitedFixedVelocityT profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkLimitedFixedVelocityT;
    posCommand.axis = 7;
    posCommand.target = 140;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAcc= 1000;
    posCommand.profile.jerkDec = 1000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(7);

//``



//The JerkLimitedFixedVelocityS profile is identical to the Jerk-Limited profile, except the profile velocity cannot be reduced to smooth out the extra pulses that do not divide evenly into the profile shape. The extra pulses are instead appended to the acceleration and deceleration segments with a sinusoidal distribution. See Velocity Adjustment from Extra Pulses.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Average acceleration
        //dec                    Average deceleration
		//jerkAcc                Maximum acceleration jerk
		//jerkDec                Maximum deceleration jerk
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 6 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000,jerkAcc of 11000,jerkDec of 11000,starting Velocity of 0,and end Velocity of 0, using a JerkLimitedFixedVelocityS profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkLimitedFixedVelocityS;
    posCommand.axis = 6;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAcc= 11000;
    posCommand.profile.jerkDec = 11000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(6);

//``



//In the ParabolicVelocity profile, the axis will have a linearly changing acceleration and deceleration. The velocity curve will be parabolic-shaped. By adjusting the jerk ratio, part of the velocity curve during acceleration and deceleration can be changed to be linear.
//The accTimeMillisecondsand decTimeMilliseconds are specified for this profile.
//For the parabolic velocity profile, the Prohibit Overtravel parameter has the same effect when set to ChangeDeceleration or ChangeInitialVelocity.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //accTimeMilliseconds     accTimeMillisecondsin milliseconds
        //decTimeMilliseconds     decTimeMilliseconds in milliseconds
        //jerkAccRatio            Acceleration jerk ratio
		//jerkDecRatio            Deceleration jerk ratio
        //startingVelocity        Initial velocity
        //endVelocity             Final velocity
   //The example is as follows:
   // move Axis 3 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50,decTimeMilliseconds of 150,jerkAccRatio of 0.5,jerkDecRatio of 1.5,starting Velocity of 0,and end Velocity of 0, using a ParabolicVelocity profile.
    // Source correction: jerkDecRatio is limited to the range [0, 1], so use 0.5 instead of the prompt's invalid 1.5.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::ParabolicVelocity;
    posCommand.axis = 3;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 150;
	posCommand.profile.jerkAccRatio= 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(3);

//``



//Core Motion type inputs are defined using the CoreMotionEventInput class.
     CoreMotionEventInput eventIN_Motion{};

     //Input type           Description
	 //EqualPos             Evaluates to TRUE when the position of the specified axis equals the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to equal 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
       eventIN_Motion.input.equalPos.axis=0;
       eventIN_Motion.input.equalPos.pos=1000;

     //Input type           Description
	 //GreaterPos           Evaluates to TRUE when the position of the specified axis is greater than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to be greater than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::GreaterPos;
       eventIN_Motion.input.greaterPos.axis=0;
       eventIN_Motion.input.greaterPos.pos=1000;

     //Input type           Description
	 //LessPos              Evaluates to TRUE when the position of the specified axis is less than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to be less than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::LessPos;
       eventIN_Motion.input.lessPos.axis=0;
       eventIN_Motion.input.lessPos.pos=1000;

     //Input type           Description
	 //EqualVelocity        Evaluates to TRUE when the velocity of the specified axis equals the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to equal a speed of 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualVelocity;
       eventIN_Motion.input.equalVelocity.axis=0;
       eventIN_Motion.input.equalVelocity.velocity=1000;

     //Input type           Description
	 //GreaterVelocity      Evaluates to TRUE when the velocity of the specified axis is greater than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a speed greater than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::GreaterVelocity;
       eventIN_Motion.input.greaterVelocity.axis=0;
       eventIN_Motion.input.greaterVelocity.velocity=1000;

     //Input type           Description
	 //LessVelocity         Evaluates to TRUE when the velocity of the specified axis is less than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a speed less than 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::LessVelocity;
       eventIN_Motion.input.lessVelocity.axis=0;
       eventIN_Motion.input.lessVelocity.velocity=1000;

     //Input type           Description
	 //EqualTrq             Evaluates to TRUE when the torque of the specified axis equals the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a torque value equal to 10.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualTrq;
       eventIN_Motion.input.equalTrq.axis=0;
       eventIN_Motion.input.equalTrq.trq=10;

     //Input type           Description
	 //GreaterTrq           Evaluates to TRUE when the torque of the specified axis is greater than the specified value, and FALSE otherwise.  
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a torque value greater than 10.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::GreaterTrq;
       eventIN_Motion.input.greaterTrq.axis=0;
       eventIN_Motion.input.greaterTrq.trq=10;

     //Input type           Description
	 //LessTrq              Evaluates to TRUE when the torque of the specified axis is less than the specified value, and FALSE otherwise.
	 //The example is as follows:
	 //Set the event input for Axis 0 to have a torque value less than 10.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::LessTrq;
       eventIN_Motion.input.lessTrq.axis=0;
       eventIN_Motion.input.lessTrq.trq=10;

     //Input type           Description
	 //OpState              Evaluates to TRUE when the operation state (Op State) of the axis is equal to the specified operation state. 
	 //This enumerator class enumerates the operation states of axes. 
	 //Enumerator
	 //Idle                  The axis is idle and not executing any commands.
     //Pos 	                The axis is executing a position command. 
	 //Jog                   The axis is executing a jog command. 
	 //Home                  The axis is executing a homing operation. 
	 //Sync                  The axis is synchronized to another axis. 
	 //GantryHome            The axis is executing a gantry homing operation. 
	 //Stop                  The axis is stopping. 
	 //Intpl                 The axis is executing an interpolation command
	 //Velocity              The axis is executing a velocity command. 
	 //ConstLinearVelocity   The axis is executing a constant linear velocity command. 
	 //Trq                   The axis is executing a torque command. 
     //DirectControl         The axis is operating in direct control mode. 
     //PVT                   The axis is executing a PVT command. 
     //ECAM                  The axis is synchronized to another axis with ECAM. 
     //SyncCatchUp           The axis is catching up to another axis. 
     //DancerControl         The axis is executing dancer control. 
	  
	 //The example is as follows:
	 //Set the input event to monitor whether the OpState of the axis is idle.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::OpState;
       eventIN_Motion.input.opState.axis=0;
       // Source correction: use the concrete native operation-state enumerator.
       eventIN_Motion.input.opState.opState=OperationState::Idle;

     //Input type           Description
	 //AxisCmdMode          Evaluates to TRUE when the axis command mode (Axis Command Mode) of the axis is the specified axis command mode.  
     //This enumerator class enumerates the cyclic command modes of axes. 
	 //Enumerator
	 //Position             The axis is in position mode and updates the position command every communication cycle.      
     //Velocity  	       The axis is in velocity mode and updates the velocity command every communication cycle. 
     //Torque 	           The axis is in torque mode and updates the torque command every communication cycle. 

	 //The example is as follows:
     //Set the input event to monitor whether the AxisCommandMode of the axis is in Position state.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::AxisCmdMode;
       eventIN_Motion.input.axisCmdMode.axis=0;
       eventIN_Motion.input.axisCmdMode.axisCommandMode=AxisCommandMode::Position;

     //Input type           Description
	 //InPos                This input function monitors the in position signal (In Pos, In Pos 2, etc.) of an axis. When the in position signal is 1, the event triggers.
	 //The example is as follows:
	 //Set the input event to monitor whether the Inpos of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::InPos;
       eventIN_Motion.input.inPos.axis=0;

     //Input type           Description
	 //PosSET               This input function monitors the position set signal (Pos Set) of an axis. When the position set signal is 1, the event triggers.
	 //The example is as follows:
	 //Set the input event to monitor whether the PosSET of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::PosSET;
       eventIN_Motion.input.posSET.axis=0;

     //Input type           Description
	 //DelayedPosSET        This input function monitors the delayed position set signal (Delayed Pos Set) of an axis. When the delayed position set signal is 1, the event triggers.
	 //The example is as follows:
	 //Set the input event to monitor whether the DelayedPosSET of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::DelayedPosSET;
       eventIN_Motion.input.delayedPosSET.axis=0;

     //Input type               Description
	 //CommandDistributedEnd    Evaluates to TRUE when the command distribution end signal (Cmd Distribution End) of the axis is 1. 
	 //The example is as follows:
	 //Set the input event to monitor whether the CommandDistributedEnd of Axis 0 is true.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::CommandDistributedEnd;
       eventIN_Motion.input.commandDistributedEnd.axis=0;

     //Input type               Description
	 //RemainingTime            Evaluates the same condition as the RemainingTime trigger motion.The condition evaluates to TRUE when the remaining time of the motion executed by the trigger axis is equal to or less than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the RemainingTime of Axis 0's movement is 100ms.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::RemainingTime;
       eventIN_Motion.input.remainingTime.axis=0;
	   eventIN_Motion.input.remainingTime.timeMilliseconds=100;
	   eventIN_Motion.input.remainingTime.disableIdleAxisTrigger=1;

     //Input type               Description
	 //RemainingDistance        Evaluates the same condition as the RemainingDistance trigger motion.The condition evaluates to TRUE when the distance remaining for the motion executed by the trigger axis is equal to or less than the trigger value.    
	 //The example is as follows:
	 //Set the input event to monitor whether the RemainingDistance of Axis 0's movement is 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::RemainingDistance;
       eventIN_Motion.input.remainingDistance.axis=0;
	   eventIN_Motion.input.remainingDistance.distance=1000;
       eventIN_Motion.input.remainingDistance.disableIdleAxisTrigger=1;

     //Input type               Description
	 //CompletedTime            Evaluates the same condition as the CompletedTime trigger motion.The condition evaluates to TRUE when the completed time of the motion executed by the trigger axis is equal to or greater than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the CompletedTime of Axis 0's movement is 100ms.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::CompletedTime;
       eventIN_Motion.input.completedTime.axis=0;
	   eventIN_Motion.input.completedTime.timeMilliseconds=100;
	   eventIN_Motion.input.completedTime.disableIdleAxisTrigger=1;

     //Input type               Description
	 //CompletedDistance        Evaluates the same condition as the CompletedDistance trigger motion.The condition evaluates to TRUE when the distance completed by the motion executed by the trigger axis is equal to or greater than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the CompletedDistance of Axis 0's movement is 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::CompletedDistance;
       eventIN_Motion.input.completedDistance.axis=0;
	   eventIN_Motion.input.completedDistance.distance=1000;
	   eventIN_Motion.input.completedDistance.disableIdleAxisTrigger=1;
	   
     //Input type               Description
	 //DistanceToTarget         Evaluates the same condition as the DistanceToTarget trigger motion.The condition evaluates to TRUE when the distance to the target position for the motion executed by the trigger axis is equal to or less than the trigger value.
	 //The example is as follows:
	 //Set the input event to monitor whether the DistanceToTarget of Axis 0's movement is 1000.
       eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::DistanceToTarget;
       eventIN_Motion.input.distanceToTarget.axis=0;
	   eventIN_Motion.input.distanceToTarget.distance=1000;
	   eventIN_Motion.input.distanceToTarget.disableIdleAxisTrigger=1;
//``



//I/O type inputs are defined using the IOEventInput class.

     //Input type               Description
	 //IOBit                    Evaluates to TRUE when the specified I/O input or output bit is 1 and FALSE otherwise.The input function triggers the event when the specified I/O bit is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether Input 1.0 is triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
	   eventIN_IO.input.ioBit.byteAddress = 1;
       eventIN_IO.input.ioBit.bitAddress = 0;
       eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Input;
    }

     //Input type               Description
	 //NotIOBit                 Evaluates to TRUE when the specified I/O input or output bit is 0 and FALSE otherwise.The input function triggers the event when either of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether Input 1.0 is not triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
	   eventIN_IO.input.notIOBit.byteAddress = 1;
       eventIN_IO.input.notIOBit.bitAddress = 0;
       eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Input;
    }

     //Input type               Description
	 //OrIOBit                  Evaluates to TRUE when either of the two specified I/O input or output bits is 1, and FALSE otherwise.The input function triggers the event when either of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether Input 0.0 or Input 0.1 is triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::OrIOBit;
       eventIN_IO.input.orIOBit.byteAddress[0] = 0;
       eventIN_IO.input.orIOBit.bitAddress[0] = 0;
       eventIN_IO.input.orIOBit.byteAddress[1] = 0;
       eventIN_IO.input.orIOBit.bitAddress[1] = 1;
       eventIN_IO.input.orIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.orIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //AndIOBit                 Evaluates to TRUE when both of the two specified I/O input or output bits are 1, and FALSE otherwise.The input function triggers the event when both of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both Input 0.0 and Input 0.1 are triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::AndIOBit;
       eventIN_IO.input.andIOBit.byteAddress[0] = 0;
       eventIN_IO.input.andIOBit.bitAddress[0] = 0;
       eventIN_IO.input.andIOBit.byteAddress[1] = 0;
       eventIN_IO.input.andIOBit.bitAddress[1] = 1;
       eventIN_IO.input.andIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.andIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //XorIOBit                 Evaluates to TRUE when only one of the two specified I/O input or output bits is 1, and FALSE otherwise.The input function triggers the event when both of the specified I/O bits are 1 or both of the specified I/O bits are 0 (this input function implements a not exclusive-or logic).
	 //The example is as follows:
	 //Set the input event to monitor whether only one of Input 0.0 and Input 0.1 is triggered.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::XorIOBit;
       eventIN_IO.input.xorIOBit.byteAddress[0] = 0;
       eventIN_IO.input.xorIOBit.bitAddress[0] = 0;
       eventIN_IO.input.xorIOBit.byteAddress[1] = 0;
       eventIN_IO.input.xorIOBit.bitAddress[1] = 1;
       eventIN_IO.input.xorIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.xorIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //NandIOBit                Evaluates to FALSE when both of the two specified I/O input or output bits are 1, and TRUE otherwise.The input function triggers the event when not both of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both Input 0.0 and Input 0.1 are triggered. If both are triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NandIOBit;
       eventIN_IO.input.nandIOBit.byteAddress[0] = 0;
       eventIN_IO.input.nandIOBit.bitAddress[0] = 0;
       eventIN_IO.input.nandIOBit.byteAddress[1] = 0;
       eventIN_IO.input.nandIOBit.bitAddress[1] = 1;
       eventIN_IO.input.nandIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.nandIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //NorIOBit                 Evaluates to FALSE when either of the two specified I/O input or output bits is 1, and TRUE otherwise.The input function triggers the event when neither of the two specified I/O bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether either Input 0.0 or Input 0.1 is triggered. If either is triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NorIOBit;
       eventIN_IO.input.norIOBit.byteAddress[0] = 0;
       eventIN_IO.input.norIOBit.bitAddress[0] = 0;
       eventIN_IO.input.norIOBit.byteAddress[1] = 0;
       eventIN_IO.input.norIOBit.bitAddress[1] = 1;
       eventIN_IO.input.norIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.norIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //XnorIOBit                Evaluates to FALSE when only one of the two specified I/O input or output bits is 1, and TRUE otherwise.NorIOBit structure of input.The input function triggers the event when both of the specified I/O bits are 1 or both of the specified I/O bits are 0 (this input function implements a not exclusive-or logic). 
	 //The example is as follows:
	 //Set the input event to monitor whether only one of Input 0.0 and Input 0.1 is triggered. If both are triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::XnorIOBit;
       eventIN_IO.input.xnorIOBit.byteAddress[0] = 0;
       eventIN_IO.input.xnorIOBit.bitAddress[0] = 0;
       eventIN_IO.input.xnorIOBit.byteAddress[1] = 0;
       eventIN_IO.input.xnorIOBit.bitAddress[1] = 1;
       eventIN_IO.input.xnorIOBit.ioSourceType[0] = IOSourceType::Input;
       eventIN_IO.input.xnorIOBit.ioSourceType[1] = IOSourceType::Input;
    }

     //Input type               Description
	 //DelayIOBit               Evaluates to TRUE when the specified I/O input or output bit has continuously been 1 for at least the specified amount of time, and FALSE otherwise.The input function triggers the event after the specified I/O bit remains 1 continuously for the specified time.	 
	 //The example is as follows:
	 //Set the input event to monitor whether Input 1.0 is triggered and remains active for 100ms.
    {
    IOEventInput eventIN_IO{};
       eventIN_IO.inputFunction = IOEventInput::IOEventInputType::DelayIOBit;
	   eventIN_IO.input.delayIOBit.byteAddress = 1;
       eventIN_IO.input.delayIOBit.bitAddress = 0;
	   eventIN_IO.input.delayIOBit.delayTime = 100;
       eventIN_IO.input.delayIOBit.ioSourceType = IOSourceType::Input;
    }
	   	  
//``



//User Memory type inputs are defined using the UserMemoryEventInput class.

     //Input type               Description
	 //MBit                     Evaluates to TRUE when the specified user memory bit is 1 and FALSE otherwise.The input function triggers the event when the specified user memory bit is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 1.0 is triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction=UserMemoryEventInput::UserMemoryEventInputType::MBit;
       // Source correction: the prompt specifies byte address 1.
       eventIN_M.input.mBit.byteAddress=1;
       eventIN_M.input.mBit.bitAddress=0;
    }

     //Input type               Description
	 //NotMBit                  Evaluates to TRUE when the specified user memory bit is 0 and FALSE otherwise.The input function triggers the event when the specified user memory bit is 0.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 1.0 is not triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction=UserMemoryEventInput::UserMemoryEventInputType::NotMBit;
       // Source correction: the prompt specifies byte address 1.
       eventIN_M.input.notMBit.byteAddress=1;
       eventIN_M.input.notMBit.bitAddress=0;
    }

     //Input type               Description
	 //OrMBit                   Evaluates to TRUE when either of the two specified user memory bits is 1, and FALSE otherwise.The input function triggers the event when either of the two specified user memory bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 0.0 or user memory 0.1 is triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::OrMBit;
       eventIN_M.input.orMBit.byteAddress[0] = 0;
       eventIN_M.input.orMBit.bitAddress[0] = 0;
       eventIN_M.input.orMBit.byteAddress[1] = 0;
       eventIN_M.input.orMBit.bitAddress[1] = 1;
    }

     //Input type               Description
	 //AndMBit                  Evaluates to TRUE when both of the two specified user memory bits are 1, and FALSE otherwise.The input function triggers the event when both of the two specified user memory bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both user memory 0.0 and user memory 0.1 are triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::AndMBit;
       eventIN_M.input.andMBit.byteAddress[0] = 0;
       eventIN_M.input.andMBit.bitAddress[0] = 0;
       eventIN_M.input.andMBit.byteAddress[1] = 0;
       eventIN_M.input.andMBit.bitAddress[1] = 1;
    }


     //Input type               Description
	 //XorMBit                  Evaluates to TRUE when only one of the two specified user memory bits is 1, and FALSE otherwise.The input function triggers the event when one but not both of the specified user memory bits is 1 (this input function implements an exclusive-or logic).
	 //The example is as follows:
	 //Set the input event to monitor whether only one of user memory 0.0 and user memory 0.1 is triggered.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::XorMBit;
       eventIN_M.input.xorMBit.byteAddress[0] = 0;
       eventIN_M.input.xorMBit.bitAddress[0] = 0;
       eventIN_M.input.xorMBit.byteAddress[1] = 0;
       eventIN_M.input.xorMBit.bitAddress[1] = 1;
    }

     //Input type               Description
	 //NandMBit                 Evaluates to FALSE when both of the two specified user memory bits are 1, and TRUE otherwise.The input function triggers the event when not both of the two specified user memory bits is 1.
	 //The example is as follows:
	 //Set the input event to monitor whether both user memory 0.0 and user memory 0.1 are triggered. If both are triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::NandMBit;
       eventIN_M.input.nandMBit.byteAddress[0] = 0;
       eventIN_M.input.nandMBit.bitAddress[0] = 0;
       eventIN_M.input.nandMBit.byteAddress[1] = 0;
       eventIN_M.input.nandMBit.bitAddress[1] = 1;
    }

     //Input type               Description
	 //XnorMBit                 Evaluates to FALSE when only one of the two specified user memory bits is 1, and TRUE otherwise.The input function triggers the event when both of the specified user memory bits are 1 or both of the specified user memory bits are 0 (this input function implements a not exclusive-or logic).
	 //The example is as follows:
	 //Set the input event to monitor whether either user memory 0.0 or user memory 0.1 is triggered. If either is triggered, the event returns FALSE; otherwise, it returns TRUE.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::XnorMBit;
       eventIN_M.input.xnorMBit.byteAddress[0] = 0;
       eventIN_M.input.xnorMBit.bitAddress[0] = 0;
       eventIN_M.input.xnorMBit.byteAddress[1] = 0;
       eventIN_M.input.xnorMBit.bitAddress[1] = 1;
    }


     //Input type               Description
	 //DelayMBit                Evaluates to TRUE when the specified user memory bit has continuously been 1 for at least the specified amount of time, and FALSE otherwise.The input function triggers the event after the specified user memory bit remains 1 continuously for the specified time.
	 //The example is as follows:
	 //Set the input event to monitor whether user memory 1.0 is triggered and remains active for 100ms.
    {
    UserMemoryEventInput eventIN_M{};
       eventIN_M.inputFunction = UserMemoryEventInput::UserMemoryEventInputType::DelayMBit;
	   eventIN_M.input.delayMBit.byteAddress = 1;
       eventIN_M.input.delayMBit.bitAddress = 0;
	   eventIN_M.input.delayMBit.delayTime = 100;
    }
	   	  
//``



//User Memory type outputs are defined using the UserMemoryEventOutput class.

     //Input type               Description
	 //SetMBit                  Sets a user memory output bit.This output function sets a user memory output bit.
	 //The example is as follows:
	 //Set the output event to make user memory 1.0 equal to 1.
    UserMemoryEventOutput eventOut_M{};
		eventOut_M.outputFunction =UserMemoryEventOutput::UserMemoryEventOutputType::SetMBit;
        eventOut_M.output.setMBit.byteAddress=1;
        eventOut_M.output.setMBit.bitAddress=0;
        eventOut_M.output.setMBit.invert=0;
//``



//Write C++ code to set an event that triggers Axis 2 to stop when Output 1.0 equals 1. The event ID is 0.

   //Axes = [2]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit, not NotIOBit, represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Stops the motion of an axis that is executing a motion command in Position or Velocity mode.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StopSingleAxis;
    // Source correction: the prompt specifies Axis 2.
    eventOut_Motion.output.stopSingleAxis.axis = 2;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(2);
	
    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


//``



// Write C++ code to Set an event to trigger a absolute position command of Axis 6 with 100 distance and 1000 velocity, when Output 1.0 = 1. Event id is 0.

   // Axes = [6]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;
 
    //Starts a position command for which an absolute target position is specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    // Source correction: the prompt specifies Axis 6.
    eventOut_Motion.output.startSinglePos.axis = 6;
    eventOut_Motion.output.startSinglePos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.startSinglePos.target = 100;
    eventOut_Motion.output.startSinglePos.velocity = 1000;
    eventOut_Motion.output.startSinglePos.acc = 10000;
    eventOut_Motion.output.startSinglePos.dec = 10000;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(6);
	
    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


//``



//Write C++ code to set an event that triggers a multi-axis absolute position command for Axis 5 and Axis 6 when Output 1.0 equals 1. The target position for Axis 5 is 100 with a velocity of 1000, and the target position for Axis 6 is 200 with a velocity of 1000. The event ID is 0.

    //Axes = [5, 6]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Starts position commands for which absolute target positions are specified for multiple axes.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartMultiplePos;
    eventOut_Motion.output.startMultiplePos.axisCount=2;
    eventOut_Motion.output.startMultiplePos.axis[0] = 5;
    eventOut_Motion.output.startMultiplePos.axis[1] = 6;
    eventOut_Motion.output.startMultiplePos.type[0] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultiplePos.type[1] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultiplePos.velocity[0] = 1000;
    eventOut_Motion.output.startMultiplePos.velocity[1] = 1000;
    eventOut_Motion.output.startMultiplePos.acc[0] = 10000;
    eventOut_Motion.output.startMultiplePos.acc[1] = 10000;
    eventOut_Motion.output.startMultiplePos.dec[0] = 10000;
    eventOut_Motion.output.startMultiplePos.dec[1] = 10000;
    eventOut_Motion.output.startMultiplePos.target[0] = 100;
    eventOut_Motion.output.startMultiplePos.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 5 and Axis 6 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 5;
    axisSel.axis[1] = 6;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }
    
	// RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers a multi-axis relative position command for Axis 10 and Axis 11 when Output 1.0 equals 1. The target position for Axis 10 is 100 with a velocity of 1000, and the target position for Axis 11 is 200 with a velocity of 1000. The event ID is 0.

    //Axes = [10, 11]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Starts position commands for which relative target positions are specified for multiple axes.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartMultipleMov;
    eventOut_Motion.output.startMultipleMov.axisCount=2;
    eventOut_Motion.output.startMultipleMov.axis[0] = 10;
    eventOut_Motion.output.startMultipleMov.axis[1] = 11;
    eventOut_Motion.output.startMultipleMov.type[0] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultipleMov.type[1] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultipleMov.velocity[0] = 1000;
    eventOut_Motion.output.startMultipleMov.velocity[1] = 1000;
    eventOut_Motion.output.startMultipleMov.acc[0] = 10000;
    eventOut_Motion.output.startMultipleMov.acc[1] = 10000;
    eventOut_Motion.output.startMultipleMov.dec[0] = 10000;
    eventOut_Motion.output.startMultipleMov.dec[1] = 10000;
    eventOut_Motion.output.startMultipleMov.target[0] = 100;
    eventOut_Motion.output.startMultipleMov.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 10 and Axis 11 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 10;
    axisSel.axis[1] = 11;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers a multi-axis absolute position linear interpolation motion command for Axis 20 and Axis 21 when Output 1.0 equals 1. The target position is (100, 200) and the velocity is 1000.The event ID is 0.

    //Axes = [20, 21]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Starts a linear interpolation command for which absolute target positions are specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::LinearIntplPos;
    eventOut_Motion.output.linearIntplPos.axisCount=2;
    eventOut_Motion.output.linearIntplPos.axis[0] = 20;
    eventOut_Motion.output.linearIntplPos.axis[1] = 21;
    eventOut_Motion.output.linearIntplPos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.linearIntplPos.velocity = 1000;
    eventOut_Motion.output.linearIntplPos.acc = 10000;
    eventOut_Motion.output.linearIntplPos.dec = 10000;
    eventOut_Motion.output.linearIntplPos.target[0] = 100;
    eventOut_Motion.output.linearIntplPos.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 20 and Axis 21 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 20;
    axisSel.axis[1] = 21;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers a multi-axis relative position linear interpolation motion command for Axis 30 and Axis 31 when Output 1.0 equals 1. The target position is (100, 200) and the velocity is 1000.The event ID is 0.

    //Axes = [30, 31]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Starts a linear interpolation command for which relative target positions are specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::LinearIntplMov;
    eventOut_Motion.output.linearIntplMov.axisCount=2;
    eventOut_Motion.output.linearIntplMov.axis[0] = 30;
    eventOut_Motion.output.linearIntplMov.axis[1] = 31;
    eventOut_Motion.output.linearIntplMov.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.linearIntplMov.velocity = 1000;
    eventOut_Motion.output.linearIntplMov.acc = 10000;
    eventOut_Motion.output.linearIntplMov.dec = 10000;
    eventOut_Motion.output.linearIntplMov.target[0] = 100;
    eventOut_Motion.output.linearIntplMov.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 30 and Axis 31 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 30;
    axisSel.axis[1] = 31;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers an emergency stop command for Axis 4 when Output 1.0 equals 0.The event ID is 0.

   //Axes = [4]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
    eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.notIOBit.bitAddress = 0;
    eventIN_IO.input.notIOBit.byteAddress = 1;

    //Stops the motion of an axis that is in Position mode using the quick stop deceleration (Quick Stop Dec).
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::ExecQuickStopSingleAxis;
    // Source correction: the prompt specifies Axis 4.
    eventOut_Motion.output.execQuickStopSingleAxis.axis = 4;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Source correction: set Output 1.0 = 0 to satisfy the prompt's trigger condition.
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x00); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(4);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers an emergency stop of the system when Output 1.0 equals 0. The event ID is 0.

   //Axes = [0]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;
	
    //Set the event input.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
    eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.notIOBit.bitAddress = 0;
    eventIN_IO.input.notIOBit.byteAddress = 1;

    //Executes an emergency stop.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::ExecEStop;
    eventOut_Motion.output.execEStop.eStopLevel=EStopLevel::Level1; //Level1 :Command all axes to decelerate to a stop at the E-Stop Dec deceleration. Depending on the E-Stop Level 1 Type parameter, a servo off signal may be sent to each axis after it stops.
                                                            //Final :Immediately send a servo off signal to all axes.

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Source correction: set Output 1.0 = 0 to satisfy the prompt's trigger condition.
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x00); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers setting Output 2.0 to 1 when Output 1.0 equals 1. The event ID is 0.

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    IOEventOutput eventOut_IO{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Set an I/O output bit.
    eventOut_IO.outputFunction = IOEventOutput::IOEventOutputType::SetIOOutBit;
    eventOut_IO.output.setIOOutBit.bitAddress =0;
    eventOut_IO.output.setIOOutBit.byteAddress = 2;
    eventOut_IO.output.setIOOutBit.invert = 0;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_IO, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
		
    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers the output to set Output 2.0 to 1 when Axis 3 moves to the position of 2000. The event ID is 0.
 
    //Axes = [3]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    // CoreMotionEventOutput eventOut_Motion{};
    IOEventOutput eventOut_IO{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    // Source correction: the prompt specifies Axis 3 at position 2000.
    eventIN_Motion.input.equalPos.axis=3;
    eventIN_Motion.input.equalPos.pos=2000;

    //Set an I/O output bit.
    eventOut_IO.outputFunction = IOEventOutput::IOEventOutputType::SetIOOutBit;
    eventOut_IO.output.setIOOutBit.bitAddress =0;
    eventOut_IO.output.setIOOutBit.byteAddress = 2;
    eventOut_IO.output.setIOOutBit.invert = 0;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_IO, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 3 to position 2000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 3;
    posCommand.target = 2000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(3);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }
	
//``



//Write C++ code to set an event that triggers the output to stop the movement of Axis 7 when Axis 7 moves to the position of 1000. The event ID is 0.

    //Axes = [7]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=7;
    eventIN_Motion.input.equalPos.pos=1000;

    //Stops the motion of an axis that is executing a motion command in Position or Velocity mode.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StopSingleAxis;
    eventOut_Motion.output.stopSingleAxis.axis=7;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 7 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 7;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(7);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }
 

//``



//Write C++ code to set an event that triggers the output to move Axis 1 to the position of 100 when Axis 0 moves to the position of 1000. The event ID is 0.

    //Axes = [0,1]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Starts a position command for which an absolute target position is specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    eventOut_Motion.output.startSinglePos.axis = 1;
    eventOut_Motion.output.startSinglePos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.startSinglePos.target = 100;
    eventOut_Motion.output.startSinglePos.velocity = 1000;
    eventOut_Motion.output.startSinglePos.acc = 10000;
    eventOut_Motion.output.startSinglePos.dec = 10000;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }
 

//``



//Write C++ code to set an event that triggers a multi-axis absolute position command for Axis 1 and Axis 2 when Axis 0 moves to the position of 1000. The target position for Axis 0 is 100 with a velocity of 1000, and the target position for Axis 1 is 200 with a velocity of 1000. The event ID is 0.

    //Axes = [0,1,2]
    // Source correction: the output axes named in the first sentence are Axis 1 and Axis 2;
    // the later "Axis 0/Axis 1" target labels are copied incorrectly.

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Starts position commands for which absolute target positions are specified for multiple axes.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartMultiplePos;
    eventOut_Motion.output.startMultiplePos.axisCount=2;
    eventOut_Motion.output.startMultiplePos.axis[0] = 1;
    eventOut_Motion.output.startMultiplePos.axis[1] = 2;
    eventOut_Motion.output.startMultiplePos.type[0] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultiplePos.type[1] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultiplePos.velocity[0] = 1000;
    eventOut_Motion.output.startMultiplePos.velocity[1] = 1000;
    eventOut_Motion.output.startMultiplePos.acc[0] = 10000;
    eventOut_Motion.output.startMultiplePos.acc[1] = 10000;
    eventOut_Motion.output.startMultiplePos.dec[0] = 10000;
    eventOut_Motion.output.startMultiplePos.dec[1] = 10000;
    eventOut_Motion.output.startMultiplePos.target[0] = 100;
    eventOut_Motion.output.startMultiplePos.target[1] = 200;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);
	
	// Wait for the motion to complete. Start a blocking wait command, returning only when Axis 1 and Axis 2 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 1;
    axisSel.axis[1] = 2;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers a multi-axis relative  position command for Axis 1 and Axis 2 when Axis 0 moves to the position of 1000. The target position for Axis 0 is 100 with a velocity of 1000, and the target position for Axis 1 is 200 with a velocity of 1000. The event ID is 0.

    //Axes = [0,1,2]
    // Source correction: the output axes named in the first sentence are Axis 1 and Axis 2;
    // the later "Axis 0/Axis 1" target labels are copied incorrectly.

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Starts position commands for which relative target positions are specified for multiple axes.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartMultipleMov;
    eventOut_Motion.output.startMultipleMov.axisCount=2;
    eventOut_Motion.output.startMultipleMov.axis[0] = 1;
    eventOut_Motion.output.startMultipleMov.axis[1] = 2;
    eventOut_Motion.output.startMultipleMov.type[0] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultipleMov.type[1] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultipleMov.velocity[0] = 1000;
    eventOut_Motion.output.startMultipleMov.velocity[1] = 1000;
    eventOut_Motion.output.startMultipleMov.acc[0] = 10000;
    eventOut_Motion.output.startMultipleMov.acc[1] = 10000;
    eventOut_Motion.output.startMultipleMov.dec[0] = 10000;
    eventOut_Motion.output.startMultipleMov.dec[1] = 10000;
    eventOut_Motion.output.startMultipleMov.target[0] = 100;
    eventOut_Motion.output.startMultipleMov.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 1 and Axis 2 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 1;
    axisSel.axis[1] = 2;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


//``



//Write C++ code to set an event that triggers a multi-axis absolute position linear interpolation motion command for Axis 1 and Axis 2 when Axis 0 moves to the position of 1000. The target positions are (100, 200) and the velocity is 1000. The event ID is 0.

    //Axes = [0,1,2]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    // Starts a linear interpolation command for which absolute target positions are specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::LinearIntplPos;
    eventOut_Motion.output.linearIntplPos.axisCount = 2;
    eventOut_Motion.output.linearIntplPos.axis[0] = 1;
    eventOut_Motion.output.linearIntplPos.axis[1] = 2;
    eventOut_Motion.output.linearIntplPos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.linearIntplPos.velocity = 1000;
    eventOut_Motion.output.linearIntplPos.acc = 10000;
    eventOut_Motion.output.linearIntplPos.dec = 10000;
    eventOut_Motion.output.linearIntplPos.target[0] = 100;
    eventOut_Motion.output.linearIntplPos.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 1 and Axis 2 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 1;
    axisSel.axis[1] = 2;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers a multi-axis relative position linear interpolation motion command for Axis 1 and Axis 2 when Axis 0 moves to the position of 1000. The target positions are (100, 200) and the velocity is 1000. The event ID is 0.

    //Axes = [0,1,2]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Starts a linear interpolation command for which relative target positions are specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::LinearIntplMov;
    eventOut_Motion.output.linearIntplMov.axisCount=2;
    eventOut_Motion.output.linearIntplMov.axis[0] = 1;
    eventOut_Motion.output.linearIntplMov.axis[1] = 2;
    eventOut_Motion.output.linearIntplMov.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.linearIntplMov.velocity = 1000;
    eventOut_Motion.output.linearIntplMov.acc = 10000;
    eventOut_Motion.output.linearIntplMov.dec = 10000;
    eventOut_Motion.output.linearIntplMov.target[0] = 100;
    eventOut_Motion.output.linearIntplMov.target[1] = 200;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 1 and Axis 2 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 1;
    axisSel.axis[1] = 2;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

//``



//Write C++ code to set an event that triggers an emergency stop command for Axis 0 when Axis 0 moves to the position of 1000. The event ID is 0.

    //Axes = [0]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Stops the motion of an axis that is in Position mode using the quick stop deceleration (Quick Stop Dec).
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::ExecQuickStopSingleAxis;
    eventOut_Motion.output.execQuickStopSingleAxis.axis=0;


    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


//``



//Write C++ code to set an event that triggers an emergency stop of the system when Axis 0 moves to the position of 1000. The event ID is 0.

    //Axes = [0]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Executes an emergency stop.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::ExecEStop;
    eventOut_Motion.output.execEStop.eStopLevel=EStopLevel::Level1; //Level1 :Command all axes to decelerate to a stop at the E-Stop Dec deceleration. Depending on the E-Stop Level 1 Type parameter, a servo off signal may be sent to each axis after it stops.
                                                            //Final :Immediately send a servo off signal to all axes.



    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


//``








// Write C++ code to move Axis 0 to 180 with velocity 1000.
// Write C++ code to start an absolute position command of Axis 0 to position 180 with 1000 velocity.

    // Axes = [0]
    // Start an absolute position command of Axis 0 to position 180 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 180;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);



//``



// Write C++ code to move Axis 1 by a 200 distance with velocity 2000.
// Write C++ code to Start a relative position command of Axis 1 by a 200 distance and 2000 velocity.
    // Axes = [1]

    // Start a relative position command of Axis 1 with 200 distance and 2000 velocity.
    // Create a command value of target as 200.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 1;
    posCommand.target = 200;
    posCommand.profile.velocity = 2000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to a specified distance relatively. e.g. 'Move 100..'
    if (const int ret = Wmx3Lib_cm.motion->StartMov(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartMov error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(1);


//``



// Write C++ code to Jog Axis 2 for 1.5s with 160 velocity, then start an absolute position command to position 10 with 1000 velocity.
// Jog Axis 2 for 1.5s with 160 velocity, then move to 10 with velocity 1000.
    // Axes = [2]

    Motion::JogCommand jogCommand{};
    jogCommand.profile.type = ProfileType::Trapezoidal;
    jogCommand.axis = 2;
    jogCommand.profile.velocity = 160;
    jogCommand.profile.acc = 10000;
    jogCommand.profile.dec = 10000;

    // Rotate the motor at the specified speed.
    if (const int ret = Wmx3Lib_cm.motion->StartJog(&jogCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartJog error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    //Jogging for 1.5 seconds
    std::this_thread::sleep_for(std::chrono::milliseconds(1500));
    
    Wmx3Lib_cm.motion->Stop(2);

    Wmx3Lib_cm.motion->Wait(2);
    
    // Create a command value of target as 10.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 2;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(2);



//``
// Write C++ code to move Axis 0 to position 180 with 1000 velocity, and then move Axis 0 by a 200 distance and 2000 velocity.
// Write C++ code to Start an absolute position command of Axis 0 to position 180 with 1000 velocity, and then start a relative position command of Axis 0 by a 200 distance and 2000 velocity.
// Axes = [0]

Motion::PosCommand posCommand{};
posCommand.axis = 0;
posCommand.target = 180;
posCommand.profile.type = ProfileType::Trapezoidal;
posCommand.profile.velocity = 1000;
posCommand.profile.acc = 10000;
posCommand.profile.dec = 10000;

// Execute command to move from current position to specified absolute position.
int ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPos error code is %d: %s\n", ret, errorString);
    return;
}
Wmx3Lib_cm.motion->Wait(0);

// Execute a relative position command of 200 with velocity 2000.
posCommand.target = 200;
posCommand.profile.velocity = 2000;
ret = Wmx3Lib_cm.motion->StartMov(&posCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartMov error code is %d: %s\n", ret, errorString);
    return;
}
Wmx3Lib_cm.motion->Wait(0);
//``

// Write C++ code to Start an absolute position path interpolation motion command of Axis 0 and 1 with velocity 1000. The 1st segment is a linear interpolation to position (-200, -200), the 2nd segment is a counterclockwise circular interpolation to position (-150, -200) with center point (0, 0), the 3rd segment is a linear interpolation to position (-180, -10), and the 4th segment is a clockwise circular interpolation to position (-10, -150) with center point (0, 0).
// clockwise: If 0, the arc will rotate in the counterclockwise direction. If 1, the arc will rotate in the clockwise direction.
// Axes = [0, 1]

AdvancedMotion adv(&Wmx3Lib);
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 1;
path.numPoints = 4;

Profile pathProfile{};
pathProfile.type = ProfileType::Trapezoidal;
pathProfile.velocity = 1000;
pathProfile.acc = 10000;
pathProfile.dec = 10000;
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.profile[i] = pathProfile;
}

path.type[0] = AdvMotion::PathIntplSegmentType::Linear;
path.type[1] = AdvMotion::PathIntplSegmentType::Circular;
path.type[2] = AdvMotion::PathIntplSegmentType::Linear;
path.type[3] = AdvMotion::PathIntplSegmentType::Circular;

path.target[0][0] = -200;
path.target[1][0] = -200;
path.target[0][1] = -150;
path.target[1][1] = -200;
path.target[0][2] = -180;
path.target[1][2] = -10;
path.target[0][3] = -10;
path.target[1][3] = -150;

path.centerPos[0][1] = 0;
path.centerPos[1][1] = 0;
path.centerPos[0][3] = 0;
path.centerPos[1][3] = 0;
// Native C++ uses +1 for counterclockwise and -1 for clockwise.
path.direction[1] = 1;
path.direction[3] = -1;

int ret = adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    char errorString[256]{};
    adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPathIntplPos error code is %d: %s\n", ret, errorString);
    return;
}

AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Set output bit 0.2 to be 1, sleep for 0.15 seconds, and then set it to be 0.
// Axes = []

IO Wmx3Lib_Io(&Wmx3Lib);
int ret = Wmx3Lib_Io.SetOutBit(0x00, 0x02, 0x01);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_Io.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("SetOutBit error code is %d: %s\n", ret, errorString);
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(150));
ret = Wmx3Lib_Io.SetOutBit(0x00, 0x02, 0x00);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_Io.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("SetOutBit error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Start an absolute position linear interpolation motion command of Axis 0 and 1 to position (300, 100) with 1000 velocity.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 300;
lin.target[1] = 100;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartLinearIntplPos(&lin);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartLinearIntplPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Start a relative position linear interpolation motion command of Axis 0 and 1 with  (200, -150) distance with 1000 velocity.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 200;
lin.target[1] = -150;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartLinearIntplMov(&lin);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartLinearIntplMov error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Start an absolute position linear interpolation motion command of Axis 0 and 1 to position (300, 100) with 1000 velocity, and then start a relative position linear interpolation motion command of Axis 0 and 1 with  (200, -150) distance with 1000 velocity.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 300;
lin.target[1] = 100;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartLinearIntplPos(&lin);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartLinearIntplPos error code is %d: %s\n", ret, errorString);
    return;
}
Wmx3Lib_cm.motion->Wait(0);

lin.target[0] = 200;
lin.target[1] = -150;
ret = Wmx3Lib_cm.motion->StartLinearIntplMov(&lin);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartLinearIntplMov error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Establish synchronous control between master axis 0 and a slave axis 1, then move Axis 0 to position 188 with velocity 1200.
// Axes = [0, 1]

int ret = Wmx3Lib_cm.sync->SetSyncMasterSlave(0, 1);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("SetSyncMasterSlave error code is %d: %s\n", ret, errorString);
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 0;
posCommand.target = 188;
posCommand.profile.type = ProfileType::Trapezoidal;
posCommand.profile.velocity = 1200;
posCommand.profile.acc = 10000;
posCommand.profile.dec = 10000;
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPos error code is %d: %s\n", ret, errorString);
    Wmx3Lib_cm.sync->ResolveSync(1);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
}
int resolveRet = Wmx3Lib_cm.sync->ResolveSync(1);
if (resolveRet != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(resolveRet, errorString, sizeof(errorString));
    std::printf("ResolveSync error code is %d: %s\n", resolveRet, errorString);
    return;
}
if (ret != 0) {
    return;
}
//``

// Write C++ code to Start a cubic spline motion command of Axis 2 and 3 with the total time of 1000ms to complete, the 1st point to 9th point are (0,0),(10,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(7,8).
// Axes = [2, 3]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 100);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("CreateSplineBuffer error code is %d: %s\n", ret, errorString);
    return;
}

AdvMotion::TotalTimeSplineCommand splineCommand{};
splineCommand.dimensionCount = 2;
splineCommand.axis[0] = 2;
splineCommand.axis[1] = 3;
splineCommand.totalTimeMilliseconds = 1000;

AdvMotion::SplinePoint splinePoint[9]{};
const double splinePositions[9][2] = {
    {0, 0}, {10, 0}, {50, 50}, {100, 100}, {100, 150},
    {0, 150}, {0, 100}, {50, 50}, {7, 8}
};
for (unsigned int i = 0; i < 9; ++i) {
    splinePoint[i].pos[0] = splinePositions[i][0];
    splinePoint[i].pos[1] = splinePositions[i][1];
}

ret = Wmx3Lib_adv.advMotion->StartCSplinePos(0, &splineCommand, 9, splinePoint);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCSplinePos error code is %d: %s\n", ret, errorString);
    Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 2;
axisSel.axis[1] = 3;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
int freeRet = Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
if (ret != 0 || freeRet != 0) {
    const int reportRet = ret != 0 ? ret : freeRet;
    char errorString[256]{};
    if (ret != 0) {
        Wmx3Lib_cm.ErrorToString(reportRet, errorString, sizeof(errorString));
    } else {
        Wmx3Lib_adv.ErrorToString(reportRet, errorString, sizeof(errorString));
    }
    std::printf("%s error code is %d: %s\n", ret != 0 ? "Wait" : "FreeSplineBuffer", reportRet, errorString);
    return;
}
//``

// Write C++ code to Create and execute a cyclic buffer memory space for Axis 4, to pisition 100 within 200 cycles, then move a relative 0 distance within 600 cycles, then to pisition -100 within 200 cycles, then sleep 1.5s, and close the cyclic buffer.
// Axes = [4]

CyclicBuffer Wmx3Lib_cyc(&Wmx3Lib);
int ret = Wmx3Lib_cyc.OpenCyclicBuffer(4, 1024);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cyc.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("OpenCyclicBuffer error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cyc.Execute(4);
if (ret != 0) {
    Wmx3Lib_cyc.CloseCyclicBuffer(4);
    return;
}

CyclicBufferSingleAxisCommand cyclicCommand{};
cyclicCommand.type = CyclicBufferCommandType::AbsolutePos;
cyclicCommand.intervalCycles = 200;
cyclicCommand.command = 100;
ret = Wmx3Lib_cyc.AddCommand(4, &cyclicCommand);
if (ret == 0) {
    cyclicCommand.type = CyclicBufferCommandType::RelativePos;
    cyclicCommand.intervalCycles = 600;
    cyclicCommand.command = 0;
    ret = Wmx3Lib_cyc.AddCommand(4, &cyclicCommand);
}
if (ret == 0) {
    cyclicCommand.type = CyclicBufferCommandType::AbsolutePos;
    cyclicCommand.intervalCycles = 200;
    cyclicCommand.command = -100;
    ret = Wmx3Lib_cyc.AddCommand(4, &cyclicCommand);
}
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cyc.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("AddCommand error code is %d: %s\n", ret, errorString);
    Wmx3Lib_cyc.CloseCyclicBuffer(4);
    return;
}

CyclicBufferSingleAxisStatus cyclicStatus{};
bool completed = false;
for (unsigned int elapsed = 0; elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_cyc.GetStatus(4, &cyclicStatus);
    if (ret != 0) {
        break;
    }
    if (cyclicStatus.remainCount == 0) {
        completed = true;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
if (ret == 0 && completed) {
    std::this_thread::sleep_for(std::chrono::milliseconds(1500));
}
const int closeRet = Wmx3Lib_cyc.CloseCyclicBuffer(4);
if (ret != 0 || !completed || closeRet != 0) {
    if (!completed && ret == 0) {
        std::printf("Cyclic buffer timed out.\n");
        return;
    }
    const int reportRet = ret != 0 ? ret : closeRet;
    char errorString[256]{};
    Wmx3Lib_cyc.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", ret != 0 ? "GetStatus" : "CloseCyclicBuffer", reportRet, errorString);
    return;
}
//``

// Write C++ code to Start the motion for a path interpolation with look ahead channel 0 for Axis 0 and 1, with velocity 500, the 1st to 4th points are (100, 0) with smoothRadius as 12.5, (100, 100) with smoothRadius as 25,(0, 100) with smoothRadius as 50, and(0, 0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
std::this_thread::sleep_for(std::chrono::milliseconds(100));
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("CreatePathIntplLookaheadBuffer error code is %d: %s\n", ret, errorString);
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.compositeVel = 500;
conf.compositeAcc = 10000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double radii[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    path.point[i].data.linear.axisCount = 2;
    path.point[i].data.linear.axis[0] = 0;
    path.point[i].data.linear.axis[1] = 1;
    path.point[i].data.linear.target[0] = targets[i][0];
    path.point[i].data.linear.target[1] = targets[i][1];
    path.point[i].data.linear.smoothRadius = radii[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
}
if (ret == 0) {
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 0;
    axisSel.axis[1] = 1;
    ret = Wmx3Lib_cm.motion->Wait(&axisSel);
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0 || freeRet != 0) {
    const int reportRet = ret != 0 ? ret : freeRet;
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("PathIntplLookahead error code is %d: %s\n", reportRet, errorString);
    return;
}
//``

// Write C++ code to Start a clockwise circular interpolation motion command of Axis 0 and 1 with center position (100, 200), arc length 360, and velocity 1000.
// Axes = [0, 1]

Motion::CenterAndLengthCircularIntplCommand circularCommand{};
circularCommand.axis[0] = 0;
circularCommand.axis[1] = 1;
circularCommand.centerPos[0] = 100;
circularCommand.centerPos[1] = 200;
circularCommand.clockwise = 1;
circularCommand.arcLengthDegree = 360;
circularCommand.profile.type = ProfileType::Trapezoidal;
circularCommand.profile.velocity = 1000;
circularCommand.profile.acc = 10000;
circularCommand.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartCircularIntplPos(&circularCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCircularIntplPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Start a helical interpolation motion command of clockwise circular interpolation of Axis 4 and 5 with center position  (100, 120), rotation degree 720, and velocity 1060, while concurrently moving axis 8 as the linear axis to position 140.
// Axes = [4, 5, 8]

Motion::HelicalIntplCommand helicalCommand{};
helicalCommand.axis[0] = 4;
helicalCommand.axis[1] = 5;
helicalCommand.zAxis = 8;
helicalCommand.centerPos[0] = 100;
helicalCommand.centerPos[1] = 120;
helicalCommand.zEndPos = 140;
helicalCommand.clockwise = 1;
helicalCommand.arcLengthDegree = 720;
helicalCommand.profile.type = ProfileType::Trapezoidal;
helicalCommand.profile.velocity = 1060;
helicalCommand.profile.acc = 10000;
helicalCommand.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartHelicalIntplPos(&helicalCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartHelicalIntplPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 3;
axisSel.axis[0] = 4;
axisSel.axis[1] = 5;
axisSel.axis[2] = 8;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/trigger.md

//``

// Write C++ code to sleep 1.6s.
// Pause for 1.6 seconds.
// Axes = []

std::this_thread::sleep_for(std::chrono::milliseconds(1600));
//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md

//``

// Write C++ code to Set an event to trigger a relative position command of Axis 0 with 100 distance and 1000 velocity, when Output 1.0 = 0. Event id is 10.
// Axes = [0]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
IO Wmx3Lib_Io(&Wmx3Lib);

// Source correction: establish the non-triggering value first, then transition Output 1.0 to 0 after enabling the NotIOBit event.
int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01);
if (ret != 0) {
    return;
}

IOEventInput eventIN_IO{};
eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Output;
eventIN_IO.input.notIOBit.byteAddress = 1;
eventIN_IO.input.notIOBit.bitAddress = 0;

CoreMotionEventOutput eventOut_Motion{};
eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartSingleMov;
eventOut_Motion.output.startSingleMov.axis = 0;
eventOut_Motion.output.startSingleMov.type = ProfileType::Trapezoidal;
eventOut_Motion.output.startSingleMov.target = 100;
eventOut_Motion.output.startSingleMov.velocity = 1000;
eventOut_Motion.output.startSingleMov.acc = 10000;
eventOut_Motion.output.startSingleMov.dec = 10000;

int eventID = 10;
ret = Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, 10);
if (ret == 0) {
    ret = Wmx3Lib_EventCtl.EnableEvent(eventID, 1);
}
if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x00);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
const int removeRet = Wmx3Lib_EventCtl.RemoveEvent(eventID);
if (ret != 0 || removeRet != 0) {
    const int reportRet = ret != 0 ? ret : removeRet;
    char errorString[256]{};
    Wmx3Lib_EventCtl.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("Event error code is %d: %s\n", reportRet, errorString);
    return;
}
//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/trigger.md

//``

// Write C++ code to Execute an absolute position linear interpolation motion command. Control Axis 0 and 1 to linearly interpolate to position (300, 100) at a velocity of 1000, with acceleration and deceleration of 10000. Set the maximum velocity of Axis 0 to 600.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 300;
lin.target[1] = 100;
lin.maxVelocity[0] = 600;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;
int ret = Wmx3Lib_cm.motion->StartLinearIntplPos(&lin);
if (ret != 0) {
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``

// Write C++ code to Execute an absolute position linear interpolation motion command. Control Axis 0 and Axis 1 to linearly interpolate to position (300, 100). Set the maximum velocity of Axis 0 to 600 and Axis 1 to 500, with a maximum acceleration and deceleration of Axis 0 to 4000 and Axis 1 to 3000.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 300;
lin.target[1] = 100;
lin.maxVelocity[0] = 600;
lin.maxVelocity[1] = 500;
lin.maxAcc[0] = 4000;
lin.maxAcc[1] = 3000;
lin.maxDec[0] = 4000;
lin.maxDec[1] = 3000;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;
int ret = Wmx3Lib_cm.motion->StartLinearIntplPos(&lin);
if (ret != 0) {
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/compiler_audit.md

//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/compiler_audit.md

//``

// Write C++ code to Execute an absolute position triggered circular interpolation motion command.Control Axis 0 and Axis 1 to perform a clockwise circular interpolation with a 50 radius to pisition (100, 0) at a velocity of 1000. Wait for 1 millisecond, then execute the trigger circular interpolation motion command. When the remaining distance of Axis 0 is 80, trigger Axis 0 and Axis 1 to perform a clockwise circular interpolation (200, 0).
// Axes = [0, 1]

Motion::RadiusAndEndCircularIntplCommand cir{};
cir.axis[0] = 0;
cir.axis[1] = 1;
cir.endPos[0] = 100;
cir.endPos[1] = 0;
cir.radius = 50;
cir.clockwise = 1;
cir.profile.type = ProfileType::Trapezoidal;
cir.profile.velocity = 1000;
cir.profile.acc = 10000;
cir.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartCircularIntplPos(&cir);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCircularIntplPos error code is %d: %s\n", ret, errorString);
    return;
}

std::this_thread::sleep_for(std::chrono::milliseconds(1));
cir.endPos[0] = 200;
cir.endPos[1] = 0;
Trigger trig{};
trig.triggerAxis = 0;
trig.triggerType = TriggerType::RemainingDistance;
trig.triggerValue = 80;
ret = Wmx3Lib_cm.motion->StartCircularIntplPos(&cir, &trig);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCircularIntplPos trigger error code is %d: %s\n", ret, errorString);
    return;
}

AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/compiler_audit.md

//``

// Write C++ code to Execute a sequence of moving position command with blocking wait command.The moving distance of Axis 0 is 100, -100 and 100 with blocking wait.
// Axes = [0]

Motion::PosCommand pos{};
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 1000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;

const double distances[3] = {100, -100, 100};
for (double distance : distances) {
    pos.target = distance;
    int ret = Wmx3Lib_cm.motion->StartMov(&pos);
    if (ret != 0) {
        char errorString[256]{};
        Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
        std::printf("StartMov error code is %d: %s\n", ret, errorString);
        return;
    }
    ret = Wmx3Lib_cm.motion->Wait(0);
    if (ret != 0) {
        return;
    }
}
//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/trigger.md

//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/trigger.md

//``


// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/compiler_audit.md

//``

// Write C++ code to Execute a simple PVT command of Axis 0 consisting of five points as a format of (Position, Velocity, Time): (0,0,0),(55,1000,100),(205,2000,200),(450,3000,300),(600,0,400)
// Axes = [0]

Motion::PVTCommand pvt{};
pvt.axis = 0;
pvt.pointCount = 5;
const double pointData[5][3] = {
    {0, 0, 0},
    {55, 1000, 100},
    {205, 2000, 200},
    {450, 3000, 300},
    {600, 0, 400},
};
for (unsigned int i = 0; i < pvt.pointCount; ++i) {
    pvt.points[i].pos = pointData[i][0];
    pvt.points[i].velocity = pointData[i][1];
    pvt.points[i].timeMilliseconds = pointData[i][2];
}

int ret = Wmx3Lib_cm.motion->StartPVT(&pvt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPVT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute a PVT interpolation command of Axis 0 and Axis 1 of 4 points as a format of (Position0, Velocity0, Time0, Position1, Velocity1, Time1): (0,0,0,0,0,0),(50,1000,100,100,2000,100),(100,2000,200,250,1000,200),(200,0,300,300,0,300)
// Axes = [0, 1]

Motion::PVTIntplCommand pvt{};
pvt.axisCount = 2;
pvt.axis[0] = 0;
pvt.axis[1] = 1;
pvt.pointCount[0] = 4;
pvt.pointCount[1] = 4;
const double pointData[2][4][3] = {
    {{0, 0, 0}, {50, 1000, 100}, {100, 2000, 200}, {200, 0, 300}},
    {{0, 0, 0}, {100, 2000, 100}, {250, 1000, 200}, {300, 0, 300}},
};
for (unsigned int axisIndex = 0; axisIndex < pvt.axisCount; ++axisIndex) {
    for (unsigned int pointIndex = 0; pointIndex < pvt.pointCount[axisIndex]; ++pointIndex) {
        pvt.points[axisIndex][pointIndex].pos = pointData[axisIndex][pointIndex][0];
        pvt.points[axisIndex][pointIndex].velocity = pointData[axisIndex][pointIndex][1];
        pvt.points[axisIndex][pointIndex].timeMilliseconds = pointData[axisIndex][pointIndex][2];
    }
}

int ret = Wmx3Lib_cm.motion->StartPVT(&pvt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPVT interpolation error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute a PT (Position-Time) command of Axis 0 of 6 points: (0,0),(100,500),(160,1000),(200,1500),(260,2000),(300,2500)
// Axes = [0]

Motion::PTCommand pt{};
pt.axis = 0;
pt.pointCount = 6;
const double pointData[6][2] = {
    {0, 0}, {100, 500}, {160, 1000},
    {200, 1500}, {260, 2000}, {300, 2500},
};
for (unsigned int i = 0; i < pt.pointCount; ++i) {
    pt.points[i].pos = pointData[i][0];
    pt.points[i].timeMilliseconds = pointData[i][1];
}

int ret = Wmx3Lib_cm.motion->StartPT(&pt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute a VT (Velocity-Time) command of Axis 0 of 6 points: (0,0),(100,500),(200,1000),(300,1500),(400,2000),(500,2500)
// Axes = [0]

Motion::VTCommand vt{};
vt.axis = 0;
vt.pointCount = 6;
const double pointData[6][2] = {
    {0, 0}, {100, 500}, {200, 1000},
    {300, 1500}, {400, 2000}, {500, 2500},
};
for (unsigned int i = 0; i < vt.pointCount; ++i) {
    vt.points[i].velocity = pointData[i][0];
    vt.points[i].timeMilliseconds = pointData[i][1];
}

int ret = Wmx3Lib_cm.motion->StartVT(&vt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartVT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute anw AT (Acceleration-Time) command of Axis 0 of 7 points: (0,0),(100,500),(100,1000),(-100,1500),(100,2000),(-100,2500),(-100,3000)
// Axes = [0]

Motion::ATCommand at{};
at.axis = 0;
at.pointCount = 7;
const double pointData[7][2] = {
    {0, 0}, {100, 500}, {100, 1000}, {-100, 1500},
    {100, 2000}, {-100, 2500}, {-100, 3000},
};
for (unsigned int i = 0; i < at.pointCount; ++i) {
    at.points[i].acc = pointData[i][0];
    at.points[i].timeMilliseconds = pointData[i][1];
}

int ret = Wmx3Lib_cm.motion->StartAT(&at);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartAT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute a total time(1s) type cubic spline of Axis 0 and Axis 1 with 9 points: (0,0),(100,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(0,0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 100);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("CreateSplineBuffer error code is %d: %s\n", ret, errorString);
    return;
}

AdvMotion::TotalTimeSplineCommand spline{};
spline.dimensionCount = 2;
spline.axis[0] = 0;
spline.axis[1] = 1;
spline.totalTimeMilliseconds = 1000;

AdvMotion::SplinePoint points[9]{};
const double positions[9][2] = {
    {0, 0}, {100, 0}, {50, 50}, {100, 100}, {100, 150},
    {0, 150}, {0, 100}, {50, 50}, {0, 0},
};
for (unsigned int i = 0; i < 9; ++i) {
    points[i].pos[0] = positions[i][0];
    points[i].pos[1] = positions[i][1];
}

ret = Wmx3Lib_adv.advMotion->StartCSplinePos(0, &spline, 9, points);
if (ret == 0) {
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 0;
    axisSel.axis[1] = 1;
    ret = Wmx3Lib_cm.motion->Wait(&axisSel);
}
const int freeRet = Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
if (ret != 0 || freeRet != 0) {
    const int reportRet = ret != 0 ? ret : freeRet;
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("Spline error code is %d: %s\n", reportRet, errorString);
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(500));
//``

// Write C++ code to Execute a trapezoidal profile type cubic spline of Axis 0 and Axis 1 with 9 points and the velocity is 1000: (0,0),(100,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(0,0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 100);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(1));

AdvMotion::ProfileSplineCommand spline{};
spline.dimensionCount = 2;
spline.axis[0] = 0;
spline.axis[1] = 1;
spline.profile.type = ProfileType::Trapezoidal;
spline.profile.velocity = 1000;
spline.profile.acc = 10000;
spline.profile.dec = 10000;

AdvMotion::SplinePoint points[9]{};
const double positions[9][2] = {
    {0, 0}, {100, 0}, {50, 50}, {100, 100}, {100, 150},
    {0, 150}, {0, 100}, {50, 50}, {0, 0},
};
for (unsigned int i = 0; i < 9; ++i) {
    points[i].pos[0] = positions[i][0];
    points[i].pos[1] = positions[i][1];
}

ret = Wmx3Lib_adv.advMotion->StartCSplinePos(0, &spline, 9, points);
if (ret == 0) {
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 0;
    axisSel.axis[1] = 1;
    ret = Wmx3Lib_cm.motion->Wait(&axisSel);
}
const int freeRet = Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
if (ret != 0 || freeRet != 0) {
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(500));
//``

// Write C++ code to Execute a velocity and acceleration limited cubic spline of Axis 0 and Axis 1 with 9 points and the velocity limit of Axis 0 and Axis 1 is 400 and 300, and the acceleration limit of Axis 0 and Axis 1 is 4000 and 3000, and the composite velocity and acceleration is 1000 and 10000: (0,0),(100,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(0,0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 200);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(1));

AdvMotion::VelAccLimitedSplineCommand spline{};
spline.dimensionCount = 2;
spline.axis[0] = 0;
spline.axis[1] = 1;
spline.velLimit[0] = 400;
spline.velLimit[1] = 300;
spline.accLimit[0] = 4000;
spline.accLimit[1] = 3000;
spline.compositeVel = 1000;
spline.compositeAcc = 10000;
spline.sampleMultiplier = 20;

AdvMotion::SplinePoint points[9]{};
const double positions[9][2] = {
    {0, 0}, {100, 0}, {50, 50}, {100, 100}, {100, 150},
    {0, 150}, {0, 100}, {50, 50}, {0, 0},
};
for (unsigned int i = 0; i < 9; ++i) {
    points[i].pos[0] = positions[i][0];
    points[i].pos[1] = positions[i][1];
}

ret = Wmx3Lib_adv.advMotion->StartCSplinePos(0, &spline, 9, points);
if (ret == 0) {
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 0;
    axisSel.axis[1] = 1;
    ret = Wmx3Lib_cm.motion->Wait(&axisSel);
}
const int freeRet = Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
if (ret != 0 || freeRet != 0) {
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(500));
//``

// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1 with velocity 1000. The 1st segment is a linear interpolation to position (100, 0), the 2nd segment is a clockwise circular interpolation to position (150, 50) with center point (100, 50), the 3rd segment is a linear interpolation to position (150, 100), the 4th segment is a clockwise circular interpolation to position (100, 150) with center point (100, 100), the 5th segment is a linear interpolation to position (0, 150), the 6th segment is a clockwise circular interpolation to position (-50, 100) with center point (0, 100), the 7th segment is a linear interpolation to position (-50, 50), the 8th segment is a clockwise circular interpolation to position (0, 0) with center point (0, 50).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 1;
path.numPoints = 8;
path.profile[0].type = ProfileType::Trapezoidal;
path.profile[0].velocity = 1000;
path.profile[0].acc = 10000;
path.profile[0].dec = 10000;

const double targets[2][8] = {
    {100, 150, 150, 100, 0, -50, -50, 0},
    {0, 50, 100, 150, 150, 100, 50, 0},
};
const double centers[2][8] = {
    {0, 100, 0, 100, 0, 0, 0, 0},
    {0, 50, 0, 100, 0, 100, 0, 50},
};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i % 2) == 1;
    path.type[i] = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    if (circular) {
        path.centerPos[0][i] = centers[0][i];
        path.centerPos[1][i] = centers[1][i];
        path.direction[i] = -1;  // Native C++: -1 is clockwise.
    }
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPathIntplPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1. The 1st segment is a linear interpolation to position (100, 0) with velocity 1000, the 2nd segment is a clockwise circular interpolation to position (150, 50) with center point (100, 50) with velocity 900, the 3rd segment is a linear interpolation to position (150, 100) with velocity 800, the 4th segment is a clockwise circular interpolation to position (100, 150) with center point (100, 100) with velocity 700, the 5th segment is a linear interpolation to position (0, 150) with velocity 600, the 6th segment is a clockwise circular interpolation to position (-50, 100) with center point (0, 100) with velocity 700, the 7th segment is a linear interpolation to position (-50, 50) with velocity 800, the 8th segment is a clockwise circular interpolation to position (0, 0) with center point (0, 50) with velocity 900. 
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 0;
path.numPoints = 8;

const double targets[2][8] = {
    {100, 150, 150, 100, 0, -50, -50, 0},
    {0, 50, 100, 150, 150, 100, 50, 0},
};
const double centers[2][8] = {
    {0, 100, 0, 100, 0, 0, 0, 0},
    {0, 50, 0, 100, 0, 100, 0, 50},
};
const double velocities[8] = {1000, 900, 800, 700, 600, 700, 800, 900};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i % 2) == 1;
    path.type[i] = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    path.profile[i].type = ProfileType::Trapezoidal;
    path.profile[i].velocity = velocities[i];
    path.profile[i].acc = 10000;
    path.profile[i].dec = 10000;
    if (circular) {
        path.centerPos[0][i] = centers[0][i];
        path.centerPos[1][i] = centers[1][i];
        path.direction[i] = -1;
    }
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1 specifying the Motion Profile for Each Segment. The 1st segment is a linear interpolation to position (100, 0) with velocity and endvelocity 1000, the 2nd segment is a clockwise circular interpolation to position (150, 50) with center point (100, 50) with velocity and endvelocity 900, the 3rd segment is a linear interpolation to position (150, 100) with velocity and endvelocity 800, the 4th segment is a clockwise circular interpolation to position (100, 150) with center point (100, 100) with velocity and endvelocity 700, the 5th segment is a linear interpolation to position (0, 150) with velocity and endvelocity 600, the 6th segment is a clockwise circular interpolation to position (-50, 100) with center point (0, 100) with velocity and endvelocity 700, the 7th segment is a linear interpolation to position (-50, 50) with velocity and endvelocity 800, the 8th segment is a clockwise circular interpolation to position (0, 0) with center point (0, 50) with velocity 900. 
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 0;
path.numPoints = 8;

const double targets[2][8] = {
    {100, 150, 150, 100, 0, -50, -50, 0},
    {0, 50, 100, 150, 150, 100, 50, 0},
};
const double centers[2][8] = {
    {0, 100, 0, 100, 0, 0, 0, 0},
    {0, 50, 0, 100, 0, 100, 0, 50},
};
const double velocities[8] = {1000, 900, 800, 700, 600, 700, 800, 900};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i % 2) == 1;
    path.type[i] = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    path.profile[i].type = ProfileType::Trapezoidal;
    path.profile[i].velocity = velocities[i];
    path.profile[i].acc = 10000;
    path.profile[i].dec = 10000;
    if (i + 1 < path.numPoints) {
        path.profile[i].endVelocity = velocities[i];
    }
    if (circular) {
        path.centerPos[0][i] = centers[0][i];
        path.centerPos[1][i] = centers[1][i];
        path.direction[i] = -1;
    }
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1 with auto smoothing and the velocity is 1000. The 1st segment is a linear interpolation to position (40, 100) with autoSmoothRadius 10, and the 2nd segment is a linear interpolation to position (80, 0) with autoSmoothRadius 20, and the 3rd segment is a linear interpolation to position (120, 100) with autoSmoothRadius 30, and the 4th segment is a linear interpolation to position (160, 0) with autoSmoothRadius 40, and the 5th segment is a linear interpolation to position (200, 100) with autoSmoothRadius 50, and the 6th segment is a linear interpolation to position (240, 0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 1;
path.enableAutoSmooth = 1;
path.numPoints = 6;
path.profile[0].type = ProfileType::Trapezoidal;
path.profile[0].velocity = 1000;
path.profile[0].acc = 10000;
path.profile[0].dec = 10000;

const double targets[2][6] = {
    {40, 80, 120, 160, 200, 240},
    {100, 0, 100, 0, 100, 0},
};
const double radii[6] = {10, 20, 30, 40, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.type[i] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    path.autoSmoothRadius[i] = radii[i];
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute a 3D path interpolation of Axis 0, 1, and 2 with velocity 200. There are 21 segments. 1)Linear interpolation to (90,0,0); 2)Circular interpolation to (100,10,0) with center (97.071,10-7.071,0); 3)Linear interpolation to (100,90,0); 4)Circular interpolation to (90,100,0) with center (97.071,97.071,0); 5)Linear interpolation to (10,100,0); 6)Circular interpolation to (0,90,0) with center (10-7.071,97.071,0); 7)Linear interpolation to (0,0,0); 8)Linear interpolation to (90,0,0); 9)Circular interpolation to (100,0,-10) with center (97.071,0,-10+7.071); 10)Linear interpolation to (100,0,-90); 11)Circular interpolation to (90,0,-100) with center (97.071,0,-97.071); 12)Linear interpolation to (10,0,-100); 13)Circular interpolation to (0,0,-90) with center (10-7.071,0,-97.071); 14)Linear interpolation to (0,0,0); 15)Linear interpolation to (0,90,0);  16)Circular interpolation to (0,100,-10) with center (0,97.071,-10+7.071); 17)Linear interpolation to (0,100,-90); 18)Circular interpolation to (0,90,-100) with center (0,97.071,-97.071); 19)Linear interpolation to (0,10,-100); 20)Circular interpolation to (0,0,-90) with center (0,10-7.071,-97.071); 21)Linear interpolation to (0,0,0).
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
AdvMotion::PathIntpl3DCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.axis[2] = 2;
path.enableConstProfile = 1;
path.numPoints = 21;
path.profile[0].type = ProfileType::Trapezoidal;
path.profile[0].velocity = 200;
path.profile[0].acc = 2000;
path.profile[0].dec = 2000;

const double targets[3][21] = {
    {90,100,100,90,10,0,0,90,100,100,90,10,0,0,0,0,0,0,0,0,0},
    {0,10,90,100,100,90,0,0,0,0,0,0,0,0,90,100,100,90,10,0,0},
    {0,0,0,0,0,0,0,0,-10,-90,-100,-100,-90,0,0,-10,-90,-100,-100,-90,0},
};
const double intermediate[3][21] = {
    {0,97.071,0,97.071,0,2.929,0,0,97.071,0,97.071,0,2.929,0,0,0,0,0,0,0,0},
    {0,2.929,0,97.071,0,97.071,0,0,0,0,0,0,0,0,0,97.071,0,97.071,0,2.929,0},
    {0,0,0,0,0,0,0,0,-2.929,0,-97.071,0,-97.071,0,0,-2.929,0,-97.071,0,-97.071,0},
};
const bool circular[21] = {
    false,true,false,true,false,true,false,false,true,false,true,
    false,true,false,false,true,false,true,false,true,false,
};
for (unsigned int point = 0; point < path.numPoints; ++point) {
    path.type[point] = circular[point]
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    for (unsigned int dimension = 0; dimension < 3; ++dimension) {
        path.target[dimension][point] = targets[dimension][point];
        if (circular[point]) {
            path.circleIntermediateTarget[dimension][point] = intermediate[dimension][point];
        }
    }
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntpl3DPos(&path);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPathIntpl3DPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 3;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
axisSel.axis[2] = 2;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
//``

// Write C++ code to Execute a path interpolation with rotation sequence consisting of four linear interpolations of Axis 0 and 1 with a rotation Axis 2, and the velocity is 1000. Disable rotating the X and Y axes around the center of rotation. The center of rotation is (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0).
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.disableXYRotationalMotion = 1;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 900;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].profile.type = ProfileType::Trapezoidal;
    path.point[i].profile.velocity = 1000;
    path.point[i].profile.acc = 2000;
    path.point[i].profile.dec = 2000;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}

if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    if (!idle && ret == 0) {
        std::printf("PathIntplWithRotation timed out.\n");
    }
    return;
}
//``

// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2, and the velocity is 100.  Sequence consisting of four linear interpolations and enable rotating the X and Y axes around the center of rotation. The center of rotation is (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0).
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 200;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].profile.type = ProfileType::Trapezoidal;
    path.point[i].profile.velocity = 100;
    path.point[i].profile.acc = 2000;
    path.point[i].profile.dec = 2000;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}

if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(1000));
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    return;
}
//``

// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 without stopping after executing each segment, and the velocity is 100. Sequence consisting of four linear interpolations and enable rotating the X and Y axes around the center of rotation. The center of rotation is (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0). Auto smoothing radius after 1st, 2nd and 3rd segment are 30, 20, 10.
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.enableAutoSmooth = 1;
conf.enableConstProfile = 1;
conf.angleCorrectionMinimumAngle = 0.01;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 200;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
const double radii[4] = {30, 20, 10, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
    path.point[i].autoSmoothRadius = radii[i];
}
path.point[0].profile.type = ProfileType::Trapezoidal;
path.point[0].profile.velocity = 100;
path.point[0].profile.acc = 2000;
path.point[0].profile.dec = 2000;

ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    return;
}
//``

// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 with stopping after executing each segment, and the velocity is 100. Sequence consisting of four linear interpolations and enable rotating the X and Y axes around the center of rotation. The center of rotation is (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0). Auto smoothing radius after 1st, 2nd and 3rd segment are 30, 20, 10.
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.enableAutoSmooth = 1;
conf.angleCorrectionMinimumAngle = 0.01;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 200;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
const double radii[4] = {30, 20, 10, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].profile.type = ProfileType::Trapezoidal;
    path.point[i].profile.velocity = 100;
    path.point[i].profile.acc = 2000;
    path.point[i].profile.dec = 2000;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
    path.point[i].autoSmoothRadius = radii[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    return;
}
//``

// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 and the velocity is 100. Sequence consisting of four linear interpolations and enable rotating the X and Y axes around the center of rotation. The center of rotation is (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0). First linearly interpolate to Point 2, then sleep 0.2s, and linearly interpolate to the last point, then sleep 0.2s, and linearly interpolate to Point 0.
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 200;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].profile.type = ProfileType::Trapezoidal;
    path.point[i].profile.velocity = 100;
    path.point[i].profile.acc = 2000;
    path.point[i].profile.dec = 2000;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
    return;
}

auto waitForIdle = [&]() -> bool {
    AdvMotion::PathIntplWithRotationStatus status{};
    for (unsigned int elapsed = 0; elapsed <= 50000; elapsed += 100) {
        ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
        if (ret != 0) {
            return false;
        }
        if (status.state == AdvMotion::PathIntplWithRotationState::Idle) {
            return true;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    std::printf("PathIntplWithRotation timed out.\n");
    return false;
};

ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(
    0, static_cast<unsigned int>(2));
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
bool sequenceOk = ret == 0 && waitForIdle();
if (sequenceOk) {
    std::this_thread::sleep_for(std::chrono::milliseconds(200));
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
    if (ret == 0) {
        ret = Wmx3Lib_cm.motion->Wait(0);
    }
    sequenceOk = ret == 0 && waitForIdle();
}
if (sequenceOk) {
    std::this_thread::sleep_for(std::chrono::milliseconds(200));
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(
        0, static_cast<unsigned int>(0));
    if (ret == 0) {
        ret = Wmx3Lib_cm.motion->Wait(0);
    }
    sequenceOk = ret == 0 && waitForIdle();
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (!sequenceOk || freeRet != 0 || singleTurnRet != 0) {
    return;
}
//``

// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 and the velocity is 100. Sequence consisting of four linear interpolations and enable rotating the X and Y axes around the center of rotation of (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0). The local center rotation of each segment is respectively (50,40),(60,50),(50,60) and (40,50).
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.enableLocalCenterOfRotation = 1;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 200;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
const double localCenters[4][2] = {{50,40}, {60,50}, {50,60}, {40,50}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].profile.type = ProfileType::Trapezoidal;
    path.point[i].profile.velocity = 100;
    path.point[i].profile.acc = 2000;
    path.point[i].profile.dec = 2000;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
    path.point[i].useLocalCenterOfRotation = 1;
    path.point[i].localCenterOfRotationDirection = 1;
    path.point[i].localCenterOfRotation[0] = localCenters[i][0];
    path.point[i].localCenterOfRotation[1] = localCenters[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    return;
}
//``

// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 and with a Z axis 3, the center of rotation is (75,75) and the velocity is 1000. There are 7 segments. 1)Linear interpolation to (100,0) and Z axis to 25; 2)Circular interpolation to (150,50) with center (100,50) and Z axis to 50; 3)Linear interpolation to (150,100) and Z axis to 75; 4)Circular interpolation to (100,150) with center (100,100) and Z axis to 100; 5)Linear interpolation to (50,150) and Z axis to 125; 6)Circular interpolation to (100,150) with center (50,100) and Z axis to 150; 7)Linear interpolation to (0,0) and Z axis to 175.
// Axes = [0, 1, 2, 3]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 75;
conf.centerOfRotation[1] = 75;
conf.enableConstProfile = 1;
conf.angleCorrectionMinimumAngle = 0.01;
conf.enableZAxis = 1;
conf.zAxis = 3;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 900;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 7;
const double targets[7][2] = {
    {100,0}, {150,50}, {150,100}, {100,150},
    {50,150}, {0,100}, {0,0},
};
const double centers[7][2] = {
    {0,0}, {100,50}, {0,0}, {100,100},
    {0,0}, {50,100}, {0,0},
};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i == 1 || i == 3 || i == 5);
    path.point[i].type = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
    path.point[i].zAxisTarget = 25.0 * (i + 1);
    if (circular) {
        path.point[i].direction = 1;
        path.point[i].centerPos[0] = centers[i][0];
        path.point[i].centerPos[1] = centers[i][1];
    }
}
path.point[0].profile.type = ProfileType::Trapezoidal;
path.point[0].profile.velocity = 1000;
path.point[0].profile.acc = 2000;
path.point[0].profile.dec = 2000;

// Source correction: segment 6 must end at (0,100), as required by the
// center (50,100) arc and by the official sample sequence.
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    return;
}
//``

// Write C++ code to Execute path interpolation with look ahead of Axis 4 and Axis 1 with velocity 1000, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0).
// Axes = [4, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
constexpr int channel = 0;
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(channel, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 4;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(channel, &conf);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    path.point[i].data.linear.axisCount = 2;
    path.point[i].data.linear.axis[0] = 4;
    path.point[i].data.linear.axis[1] = 1;
    path.point[i].data.linear.target[0] = targets[i][0];
    path.point[i].data.linear.target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(channel, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(channel);
}

if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(4);
}
AdvMotion::PathIntplLookaheadStatus status{};
bool stopped = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(channel, &status);
    if (ret != 0) {
        break;
    }
    if (status.state == AdvMotion::PathIntplLookaheadState::Stopped) {
        stopped = true;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
if (ret != 0 || !stopped || freeRet != 0) {
    if (!stopped && ret == 0) {
        std::printf("PathIntplLookahead timed out.\n");
    }
    return;
}
//``

// Write C++ code to Execute path interpolation with look ahead of Axis 5 and Axis 1 with velocity 1000, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0). First start executing it for 0.5s, then stop and sleep for 1s, and then resume it.
// Axes = [5, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
constexpr int channel = 5;
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(channel, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 5;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(channel, &conf);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    path.point[i].data.linear.axisCount = 2;
    path.point[i].data.linear.axis[0] = 5;
    path.point[i].data.linear.axis[1] = 1;
    path.point[i].data.linear.target[0] = targets[i][0];
    path.point[i].data.linear.target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(channel, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(channel);
}
if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    ret = Wmx3Lib_adv.advMotion->StopPathIntplLookahead(channel);
}
if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(1000));
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(channel);
}

if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(5);
}
AdvMotion::PathIntplLookaheadStatus status{};
bool stopped = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(channel, &status);
    if (ret != 0) {
        break;
    }
    if (status.state == AdvMotion::PathIntplLookaheadState::Stopped) {
        stopped = true;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
if (ret != 0 || !stopped || freeRet != 0) {
    return;
}
//``

// Write C++ code to Execute path interpolation with look ahead of Axis 6 and Axis 1 with velocity 1000, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0).
// Axes = [6, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
constexpr int channel = 0;
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(channel, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 6;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(channel, &conf);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    path.point[i].data.linear.axisCount = 2;
    path.point[i].data.linear.axis[0] = 6;
    path.point[i].data.linear.axis[1] = 1;
    path.point[i].data.linear.target[0] = targets[i][0];
    path.point[i].data.linear.target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(channel, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(channel);
}

if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(6);
}
AdvMotion::PathIntplLookaheadStatus status{};
bool stopped = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(channel, &status);
    if (ret != 0) {
        break;
    }
    if (status.state == AdvMotion::PathIntplLookaheadState::Stopped) {
        stopped = true;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
if (ret != 0 || !stopped || freeRet != 0) {
    return;
}
//``
// Write C++ code to Execute path interpolation with look ahead of Axis 7 and Axis 1 with velocity 1000, with a sample distance 100, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0), while the smoothRadius are 12.5, 25 and 50.
// Axes = [7, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);

// Create the path interpolation with look ahead buffer.
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

// Configure the path interpolation with look ahead channel.
AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 7;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
// The commanded axes will automatically change to Idle after all commands have executed.
conf.stopOnEmptyBuffer = true;
// Sample the profile at every specified distance along the path.
conf.sampleDistance = 100;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

// Add the path interpolation with look ahead commands.
AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double smoothRadius[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 7;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = targets[i][0];
    point.data.linear.target[1] = targets[i][1];
    point.data.linear.smoothRadius = smoothRadius[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}

// Execute path interpolation with look ahead.
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

// Wait for the path interpolation with look ahead to complete.
ret = Wmx3Lib_cm.motion->Wait(7);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}

// Free the buffer only when the channel is no longer using it.
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 5 and Axis 1 with velocity 1000, composite acceleration 2000, and the acceleration limit  for each axis is 1500, with a sample distance 100, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0), while the smoothRadius are 12.5, 25 and 50.
// Axes = [5, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 5;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 100;
conf.accLimit[0] = 1500;
conf.accLimit[1] = 1500;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double smoothRadius[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 5;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = targets[i][0];
    point.data.linear.target[1] = targets[i][1];
    point.data.linear.smoothRadius = smoothRadius[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(5);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 6 and Axis 1 with velocity 1000, composite acceleration 2000, and the acceleration limit for each axis is 1500, and the velocity limit for Axis 6 and 1 is 700 and 500,  with a sample distance 100, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0), while the smoothRadius are 12.5, 25 and 50.
// Axes = [6, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 6;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 100;
conf.accLimit[0] = 1500;
conf.accLimit[1] = 1500;
conf.velocityLimit[0] = 700;
conf.velocityLimit[1] = 500;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double smoothRadius[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 6;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = targets[i][0];
    point.data.linear.target[1] = targets[i][1];
    point.data.linear.smoothRadius = smoothRadius[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(6);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 7 and Axis 1 with velocity 1000, with a sample distance 50 and angle tolerance 11, consisting of 36 linear interpolations to comprise a counterclockwise circle which starts from (0,0) and the radius is 200.
// Axes = [7, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 7;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 4000;
conf.sampleDistance = 50;
conf.stopOnEmptyBuffer = true;
conf.setAngleTolerance = true;
conf.angleToleranceDegrees = 11;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 36;
constexpr double pi = 3.14159265358979323846;
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const double angle = static_cast<double>(i + 1) / 36.0 * 2.0 * pi;
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 7;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = -200.0 + 200.0 * std::cos(angle);
    point.data.linear.target[1] = 200.0 * std::sin(angle);
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(7);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to execute path interpolation with look ahead of Axis 8 and Axis 1 with velocity 1000, with a sample distance 50, the smoothRadius 20, consisting of 36 linear interpolations to comprise a counterclockwise circle which starts from (0,0) and the radius is 200.
// Axes = [8, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 8;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 4000;
conf.sampleDistance = 50;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 36;
constexpr double pi = 3.14159265358979323846;
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const double angle = static_cast<double>(i + 1) / 36.0 * 2.0 * pi;
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 8;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = -200.0 + 200.0 * std::cos(angle);
    point.data.linear.target[1] = 200.0 * std::sin(angle);
    point.data.linear.smoothRadius = 20;
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(8);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to execute path interpolation with look ahead of Axis 9 and Axis 1 with velocity 1000, with a sample distance 50, consisting of four circular interpolations defined as (throughPos0,throughPos1,endPos0,endPos1): (50,50,100,0),(50,-50,0,0),(-50,50,-100,0),(-50,-50,0,0).
// Axes = [9, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 9;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 4000;
conf.sampleDistance = 50;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double circularData[4][4] = {
    {50, 50, 100, 0},
    {50, -50, 0, 0},
    {-50, 50, -100, 0},
    {-50, -50, 0, 0}
};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEndCircular;
    point.data.throughAndEndCircular.axis[0] = 9;
    point.data.throughAndEndCircular.axis[1] = 1;
    point.data.throughAndEndCircular.throughPos[0] = circularData[i][0];
    point.data.throughAndEndCircular.throughPos[1] = circularData[i][1];
    point.data.throughAndEndCircular.endPos[0] = circularData[i][2];
    point.data.throughAndEndCircular.endPos[1] = circularData[i][3];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(9);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 2 and Axis 1 with velocity 1000, with a sample distance 50, and with the velocityLimit of axis 1 set to 500, consisting of four circular interpolations defined as (throughPos0,throughPos1,endPos0,endPos1): (50,50,100,0),(50,-50,0,0),(-50,50,-100,0),(-50,-50,0,0).
// Axes = [2, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 2;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 4000;
conf.sampleDistance = 50;
conf.stopOnEmptyBuffer = true;
conf.velocityLimit[0] = 0;
conf.velocityLimit[1] = 500;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double circularData[4][4] = {
    {50, 50, 100, 0},
    {50, -50, 0, 0},
    {-50, 50, -100, 0},
    {-50, -50, 0, 0}
};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEndCircular;
    point.data.throughAndEndCircular.axis[0] = 2;
    point.data.throughAndEndCircular.axis[1] = 1;
    point.data.throughAndEndCircular.throughPos[0] = circularData[i][0];
    point.data.throughAndEndCircular.throughPos[1] = circularData[i][1];
    point.data.throughAndEndCircular.endPos[0] = circularData[i][2];
    point.data.throughAndEndCircular.endPos[1] = circularData[i][3];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(2);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 9 and Axis 1 with velocity 1000, with a sample distance 2, consisting of two linear interpolations: (50,0),(50,50). After executing 0.1s, dynamically add two linear interpolations: (50,100),(100,100).
// Axes = [9, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 9;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 2;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 2;
const double initialTargets[2][2] = {{50, 0}, {50, 50}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 9;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = initialTargets[i][0];
    point.data.linear.target[1] = initialTargets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

std::this_thread::sleep_for(std::chrono::milliseconds(100));
const double appendedTargets[2][2] = {{50, 100}, {100, 100}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].data.linear.target[0] = appendedTargets[i][0];
    path.point[i].data.linear.target[1] = appendedTargets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "Dynamic AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(9);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 8 and Axis 1 with velocity 1000, with a sample distance 100, consisting of four sequences: linear interpolations to (100,0), linear interpolations to (100,100), sleep 0.5s, linear interpolations to (0,0), while the smoothRadius is 30.
// Axes = [8, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 8;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 100;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
for (unsigned int i : {0u, 1u, 3u}) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 8;
    point.data.linear.axis[1] = 1;
}
path.point[0].data.linear.target[0] = 100;
path.point[0].data.linear.target[1] = 0;
path.point[0].data.linear.smoothRadius = 30;
path.point[1].data.linear.target[0] = 100;
path.point[1].data.linear.target[1] = 100;
path.point[1].data.linear.smoothRadius = 30;
path.point[2].type = AdvMotion::PathIntplLookaheadSegmentType::Sleep;
path.point[2].data.sleep.milliseconds = 500;
path.point[3].data.linear.target[0] = 0;
path.point[3].data.linear.target[1] = 0;

ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(8);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 7 and Axis 1 with velocity 1000, with a sample distance 100, consisting of eight sequences: linear interpolations to (100,0), linear interpolations to (100,100), linear interpolations to (60,100), set output 0.0 to 1, linear interpolations to (40,100),  set output 0.0 to 0, linear interpolations to (0,100), linear interpolations to (10,20), while the smoothRadius is 30.
// Axes = [7, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 7;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 100;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 8;
const unsigned int linearIndices[6] = {0, 1, 2, 4, 6, 7};
const double targets[6][2] = {
    {100, 0}, {100, 100}, {60, 100}, {40, 100}, {0, 100}, {10, 20}
};
for (unsigned int i = 0; i < 6; ++i) {
    auto &point = path.point[linearIndices[i]];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 7;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = targets[i][0];
    point.data.linear.target[1] = targets[i][1];
    point.data.linear.smoothRadius = (i < 5) ? 30 : 0;
}
for (unsigned int i : {3u, 5u}) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit;
    point.data.setOutputBit.type = AdvMotion::PathIntplOutputType::Immediate;
    point.data.setOutputBit.source = AdvMotion::PathIntplOutputSource::IOOutput;
    point.data.setOutputBit.byteAddress = 0;
    point.data.setOutputBit.bitAddress = 0;
}
path.point[3].data.setOutputBit.value = 1;
path.point[5].data.setOutputBit.value = 0;

ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(7);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 6 and Axis 1 with velocity 1000, with a sample distance 100, consisting of two sequences: set output 0.0 to 1 when completed distance is 20, linear interpolations to (40,0).
// Axes = [6, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 6;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 2;
path.point[0].type = AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit;
path.point[0].data.setOutputBit.type = AdvMotion::PathIntplOutputType::CompletedDist;
path.point[0].data.setOutputBit.triggerValue = 20;
path.point[0].data.setOutputBit.source = AdvMotion::PathIntplOutputSource::IOOutput;
path.point[0].data.setOutputBit.byteAddress = 0;
path.point[0].data.setOutputBit.bitAddress = 0;
path.point[0].data.setOutputBit.value = 1;
path.point[1].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
path.point[1].data.linear.axisCount = 2;
path.point[1].data.linear.axis[0] = 6;
path.point[1].data.linear.axis[1] = 1;
path.point[1].data.linear.target[0] = 40;
path.point[1].data.linear.target[1] = 0;

ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(6);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 5 and Axis 1 with velocity 1000, with a sample distance 100, consisting of three sequences: set output 0.0 to 1 when completed distance is 20, set output 0.0 to 1 when remaining distance is 10, linear interpolations to (40,0).
// Axes = [5, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 5;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 3;
for (unsigned int i = 0; i < 2; ++i) {
    auto &output = path.point[i];
    output.type = AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit;
    output.data.setOutputBit.source = AdvMotion::PathIntplOutputSource::IOOutput;
    output.data.setOutputBit.byteAddress = 0;
    output.data.setOutputBit.bitAddress = 0;
    output.data.setOutputBit.value = 1;
}
path.point[0].data.setOutputBit.type = AdvMotion::PathIntplOutputType::CompletedDist;
path.point[0].data.setOutputBit.triggerValue = 20;
path.point[1].data.setOutputBit.type = AdvMotion::PathIntplOutputType::RemainingDist;
path.point[1].data.setOutputBit.triggerValue = 10;
path.point[2].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
path.point[2].data.linear.axisCount = 2;
path.point[2].data.linear.axis[0] = 5;
path.point[2].data.linear.axis[1] = 1;
path.point[2].data.linear.target[0] = 40;
path.point[2].data.linear.target[1] = 0;

ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(5);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 4 and Axis 1 with velocity 1000, with a sample distance 100, consisting of three sequences: set output 0.0 to 1 when completed distance is 20, set output 0.0 to 1 when remaining distance is 10, linear interpolations to (40,0).
// Axes = [4, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 4;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 3;
for (unsigned int i = 0; i < 2; ++i) {
    auto &output = path.point[i];
    output.type = AdvMotion::PathIntplLookaheadSegmentType::SetOutputBit;
    output.data.setOutputBit.source = AdvMotion::PathIntplOutputSource::IOOutput;
    output.data.setOutputBit.byteAddress = 0;
    output.data.setOutputBit.bitAddress = 0;
    output.data.setOutputBit.value = 1;
}
path.point[0].data.setOutputBit.type = AdvMotion::PathIntplOutputType::CompletedDist;
path.point[0].data.setOutputBit.triggerValue = 20;
path.point[1].data.setOutputBit.type = AdvMotion::PathIntplOutputType::RemainingDist;
path.point[1].data.setOutputBit.triggerValue = 10;
path.point[2].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
path.point[2].data.linear.axisCount = 2;
path.point[2].data.linear.axis[0] = 4;
path.point[2].data.linear.axis[1] = 1;
path.point[2].data.linear.target[0] = 40;
path.point[2].data.linear.target[1] = 0;

ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(4);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 3 and Axis 1 with velocity 1000, with a sample distance 10, consisting of four linear interpolations: (100,0) with velocity 900,(100,100) with velocity 700,(0,100) with velocity 500,(0,0) with velocity 300, while the smoothRadius is 30.
// Axes = [3, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 3;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 10;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double velocities[4] = {900, 700, 500, 300};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 3;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = targets[i][0];
    point.data.linear.target[1] = targets[i][1];
    point.data.linear.smoothRadius = (i < 3) ? 30 : 0;
    point.data.linear.setSegmentCompositeVel = true;
    point.data.linear.segmentCompositeVel = velocities[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(3);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 7, 1 and 2 with velocity 100, composite acceleration 1000, and the acceleration limit for Axis 7, 1 and 2 is 300, 600 and 900, with a sample distance 100, consisting of three linear interpolations: (40,60,70),(30,20,120),(0,0,0), while the smoothRadius is 5.
// Axes = [7, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 3;
conf.axis[0] = 7;
conf.axis[1] = 1;
conf.axis[2] = 2;
conf.compositeVel = 100;
conf.compositeAcc = 1000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
conf.accLimit[0] = 300;
conf.accLimit[1] = 600;
conf.accLimit[2] = 900;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 3;
const double targets[3][3] = {{40, 60, 70}, {30, 20, 120}, {0, 0, 0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 3;
    point.data.linear.axis[0] = 7;
    point.data.linear.axis[1] = 1;
    point.data.linear.axis[2] = 2;
    for (unsigned int j = 0; j < 3; ++j) {
        point.data.linear.target[j] = targets[i][j];
    }
    point.data.linear.smoothRadius = (i < 2) ? 5 : 0;
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(7);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to Execute path interpolation with look ahead of Axis 8, 1 and 2 with velocity 1000, and Axis 3 as the auxiliary axis, consisting of two circular interpolations defined as (throughPos0,throughPos1,throughPos2,endPos0,endPos1,endPos2,auxiliaryTarget): (70.71,29.29,0,100,100,0,50),(29.29,70.71,0,0,0,0,100).
// Axes = [8, 1, 2, 3]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 4;
conf.axis[0] = 8;
conf.axis[1] = 1;
conf.axis[2] = 2;
conf.axis[3] = 3;
conf.compositeVel = 1000;
conf.compositeAcc = 4000;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 2;
const double throughPos[2][3] = {{70.71, 29.29, 0}, {29.29, 70.71, 0}};
const double endPos[2][3] = {{100, 100, 0}, {0, 0, 0}};
const double auxiliaryTarget[2] = {50, 100};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEnd3DCircular;
    auto &circular = point.data.throughAndEnd3DCircular;
    circular.axis[0] = 8;
    circular.axis[1] = 1;
    circular.axis[2] = 2;
    for (unsigned int j = 0; j < 3; ++j) {
        circular.throughPos[j] = throughPos[i][j];
        circular.endPos[j] = endPos[i][j];
    }
    circular.auxiliaryAxisCount = 1;
    circular.auxiliaryAxis[0] = 3;
    circular.auxiliaryTarget[0] = auxiliaryTarget[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(8);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/ecam.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/ecam.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/ecam.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/ecam.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/ecam.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/ecam.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md


//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md


//``


// Write C++ code to set the pitch error compensation table for Axis 9 with the following data points: (0, 10), (100, -10), (200, 15), (300, -15). Then, Axis 9 moves from 0 to the absolute position 300 at a speed of 1000.
// Axes = [9]

// Stop logging just in case it is already active.
Log WMX3Log(&Wmx3Lib);
WMX3Log.StopLog(0);
std::this_thread::sleep_for(std::chrono::milliseconds(10));

// Log the command position after compensation offsets have been applied.
CoreMotionLogInput cmLogIn_0{};
cmLogIn_0.axisSelection.axisCount = 1;
cmLogIn_0.axisSelection.axis[0] = 9;
cmLogIn_0.axisOptions.compCommandPos = 1;
int ret = WMX3Log.SetLog(0, &cmLogIn_0);
if (ret != 0 || WMX3Log.StartLog(0) != 0) {
    std::cerr << "Log setup failed\n";
    return;
}

Compensation Wmx3Lib_comp(&Wmx3Lib);
PitchErrorCompensationData pitchError{};
pitchError.enable = 1;
pitchError.pitchInterval = 100;
pitchError.pitchCount = 4;
pitchError.pitchOriginIndex = 0;
pitchError.pitchOriginPosition = 0;
const double compensationValues[4] = {10, -10, 15, -15};
for (int i = 0; i < pitchError.pitchCount; ++i) {
    pitchError.pitchCompensationValue[i] = compensationValues[i];
}
ret = Wmx3Lib_comp.SetPitchErrorCompensation(9, &pitchError);
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "SetPitchErrorCompensation error code is " << ret << '\n';
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 9;
posCommand.target = 300;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(9);
}
WMX3Log.StopLog(0);
if (ret != 0) {
    std::cerr << "Axis 9 motion failed\n";
    return;
}

//``


// Write C++ code to set the pitch error compensation table for Axis 0 with the following data points: (0, 10), (100, -10), (200, 15), (300, -15).The edgeDropoffDistance parameter is set to 50.Then, Axis 0 moves from -100 to the absolute position 300 at a speed of 100.
// Axes = [0]

Log WMX3Log(&Wmx3Lib);
WMX3Log.StopLog(0);
CoreMotionLogInput cmLogIn_0{};
cmLogIn_0.axisSelection.axisCount = 1;
cmLogIn_0.axisSelection.axis[0] = 0;
cmLogIn_0.axisOptions.compCommandPos = 1;
int ret = WMX3Log.SetLog(0, &cmLogIn_0);
if (ret != 0 || WMX3Log.StartLog(0) != 0) {
    std::cerr << "Log setup failed\n";
    return;
}

// Source correction: both moves use the requested velocity of 100.
Motion::PosCommand posCommand{};
posCommand.axis = 0;
posCommand.target = -100;
posCommand.profile = Profile::SetupTrapezoidal(100, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "Initial Axis 0 motion failed\n";
    return;
}

Compensation Wmx3Lib_comp(&Wmx3Lib);
PitchErrorCompensationData pitchError{};
pitchError.enable = 1;
pitchError.pitchInterval = 100;
pitchError.pitchCount = 4;
pitchError.pitchOriginIndex = 0;
pitchError.pitchOriginPosition = 0;
pitchError.edgeDropoffDistance = 50;
const double compensationValues[4] = {10, -10, 15, -15};
for (int i = 0; i < pitchError.pitchCount; ++i) {
    pitchError.pitchCompensationValue[i] = compensationValues[i];
}
ret = Wmx3Lib_comp.SetPitchErrorCompensation(0, &pitchError);
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "SetPitchErrorCompensation error code is " << ret << '\n';
    return;
}

posCommand.target = 300;
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
WMX3Log.StopLog(0);
if (ret != 0) {
    std::cerr << "Final Axis 0 motion failed\n";
    return;
}

//``


// Write C++ code to set the positive direction BacklashCompensation for Axis 14. Then, Move Axis 14 from 0 to the absolute position 300 at a speed of 1000.
// Axes = [14]

Log WMX3Log(&Wmx3Lib);
WMX3Log.StopLog(0);
CoreMotionLogInput cmLogIn_0{};
cmLogIn_0.axisSelection.axisCount = 1;
cmLogIn_0.axisSelection.axis[0] = 14;
cmLogIn_0.axisOptions.compCommandPos = 1;
int ret = WMX3Log.SetLog(0, &cmLogIn_0);
if (ret != 0 || WMX3Log.StartLog(0) != 0) {
    std::cerr << "Log setup failed\n";
    return;
}

Compensation Wmx3Lib_comp(&Wmx3Lib);
BacklashCompensationData backlash{};
backlash.enable = 1;
backlash.offsetDirection = 1;
backlash.backlashHigh = 20;
backlash.backlashLow = 5;
backlash.distanceHigh = 200;
backlash.distanceLow = 100;
ret = Wmx3Lib_comp.SetBacklashCompensation(14, &backlash);
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "SetBacklashCompensation error code is " << ret << '\n';
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 14;
posCommand.target = 300;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(14);
}
const int disableRet = Wmx3Lib_comp.DisableBacklashCompensation(14);
WMX3Log.StopLog(0);
if (ret != 0 || disableRet != 0) {
    std::cerr << "Axis 14 motion or compensation cleanup failed\n";
    return;
}

//``


// Write C++ code to demonstrate a position synchronous output(PSO) function of Axis 12 using the LessThan comparison type. The position synchronization comparison values of Axis 12 are: 100, 200, 300, with the position synchronization output point at 1.2. Move Axis 12 to 400, with a speed of 500, and acceleration and deceleration are set to 5000.
// Axes = [12]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
EventControl::PSOStatus psoStatus{};
int ret = Wmx3Lib_EventCtl.GetPSOStatus(0, &psoStatus);
if (ret != 0) {
    std::cerr << "GetPSOStatus error code is " << ret << '\n';
    return;
}
if (psoStatus.enabled != 0) {
    ret = Wmx3Lib_EventCtl.StopPSO(0);
    if (ret != 0) {
        std::cerr << "StopPSO error code is " << ret << '\n';
        return;
    }
}

EventControl::PSOOutput psoOutput{};
psoOutput.outputType = EventControl::PSOOutputType::IOOutput;
psoOutput.byteAddress = 1;
psoOutput.bitAddress = 2;
psoOutput.invert = 0;
EventControl::ComparatorSource comparator{};
comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
comparator.axis = 12;

ret = Wmx3Lib_EventCtl.SetPSOConfig(
    0, EventControl::ComparisonType::LessThan, &comparator, &psoOutput, 0);
double points[3] = {100, 200, 300};
if (ret == 0) {
    ret = Wmx3Lib_EventCtl.SetPSOMultipleData(0, 3, points);
}
int psoCount = 0;
if (ret == 0) {
    ret = Wmx3Lib_EventCtl.GetPSODataCount(0, &psoCount);
}
if (ret == 0 && psoCount == 3) {
    ret = Wmx3Lib_EventCtl.StartPSO(0);
}
if (ret != 0 || psoCount != 3) {
    std::cerr << "PSO channel 0 setup failed\n";
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 12;
posCommand.target = 400;
posCommand.profile = Profile::SetupTrapezoidal(500, 5000, 5000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(12);
}
const int stopRet = Wmx3Lib_EventCtl.StopPSO(0);
if (ret != 0 || stopRet != 0) {
    std::cerr << "PSO motion or cleanup failed\n";
    return;
}

//``


// Write C++ code to demonstrate a position synchronous output(PSO) function of Axis 7 using the Equal, PositiveDirection, and NegativeDirection comparison type. Channel 0, 1, 2 are used, each with identical parameter settings except for the comparison type. The position synchronization comparison values are: 150, 300, 450, with the position synchronization output point at 6.0, 7.1, 8.2. Move Axis 7 to 500, with a speed of 1000, and acceleration and deceleration are set to 10000.
// Axes = [7]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
const EventControl::ComparisonType::T comparison[3] = {
    EventControl::ComparisonType::Equal,
    EventControl::ComparisonType::PositiveDirection,
    EventControl::ComparisonType::NegativeDirection
};
const unsigned int byteAddress[3] = {6, 7, 8};
const unsigned char bitAddress[3] = {0, 1, 2};
double points[3] = {150, 300, 450};
EventControl::ComparatorSource comparator{};
comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
comparator.axis = 7;

int ret = 0;
for (unsigned int channel = 0; channel < 3; ++channel) {
    EventControl::PSOStatus status{};
    ret = Wmx3Lib_EventCtl.GetPSOStatus(channel, &status);
    if (ret == 0 && status.enabled != 0) {
        ret = Wmx3Lib_EventCtl.StopPSO(channel);
    }
    EventControl::PSOOutput output{};
    output.outputType = EventControl::PSOOutputType::IOOutput;
    output.byteAddress = byteAddress[channel];
    output.bitAddress = bitAddress[channel];
    output.invert = 0;
    if (ret == 0) {
        ret = Wmx3Lib_EventCtl.SetPSOConfig(
            channel, comparison[channel], &comparator, &output, 0);
    }
    if (ret == 0) {
        ret = Wmx3Lib_EventCtl.SetPSOMultipleData(channel, 3, points);
    }
    if (ret != 0) {
        break;
    }
}
for (unsigned int channel = 0; channel < 3 && ret == 0; ++channel) {
    ret = Wmx3Lib_EventCtl.StartPSO(channel);
}
if (ret != 0) {
    for (unsigned int channel = 0; channel < 3; ++channel) {
        Wmx3Lib_EventCtl.StopPSO(channel);
    }
    std::cerr << "PSO setup failed\n";
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 7;
posCommand.target = 500;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(7);
}
int cleanupRet = 0;
for (unsigned int channel = 0; channel < 3; ++channel) {
    const int channelRet = Wmx3Lib_EventCtl.StopPSO(channel);
    if (cleanupRet == 0) {
        cleanupRet = channelRet;
    }
}
if (ret != 0 || cleanupRet != 0) {
    std::cerr << "PSO motion or cleanup failed\n";
    return;
}

//``


// Write C++ code to demonstrate a position synchronous output(PSO) function of Axis 9 using the Equal, PositiveDirection, and NegativeDirection comparison type. Channel 0, 1, 2 are used, each with identical parameter settings except for the comparison type. Interval position synchronization output parameters: rangeStart = 0, rangeEnd = 400, and interval = 100 with the position synchronization output point at 3.0, 4.1, 5.2. Move Axis 9 to 610, with a speed of 1000, and acceleration and deceleration are set to 10000.
// Axes = [9]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
// Source correction: use the prompt's Equal, PositiveDirection, and NegativeDirection types.
const EventControl::ComparisonType::T comparison[3] = {
    EventControl::ComparisonType::Equal,
    EventControl::ComparisonType::PositiveDirection,
    EventControl::ComparisonType::NegativeDirection
};
const unsigned int byteAddress[3] = {3, 4, 5};
const unsigned char bitAddress[3] = {0, 1, 2};
EventControl::ComparatorSource comparator{};
comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
comparator.axis = 9;

int ret = 0;
for (unsigned int channel = 0; channel < 3; ++channel) {
    EventControl::PSOStatus status{};
    ret = Wmx3Lib_EventCtl.GetPSOStatus(channel, &status);
    if (ret == 0 && status.enabled != 0) {
        ret = Wmx3Lib_EventCtl.StopPSO(channel);
    }
    EventControl::PSOOutput output{};
    output.outputType = EventControl::PSOOutputType::IOOutput;
    output.byteAddress = byteAddress[channel];
    output.bitAddress = bitAddress[channel];
    output.invert = 0;
    if (ret == 0) {
        ret = Wmx3Lib_EventCtl.SetPSOConfig(
            channel, comparison[channel], &comparator, &output, 0);
    }
    if (ret == 0) {
        ret = Wmx3Lib_EventCtl.SetPSOIntervalData(channel, 0, 400, 100);
    }
    if (ret != 0) {
        break;
    }
}
for (unsigned int channel = 0; channel < 3 && ret == 0; ++channel) {
    ret = Wmx3Lib_EventCtl.StartPSO(channel);
}
if (ret != 0) {
    for (unsigned int channel = 0; channel < 3; ++channel) {
        Wmx3Lib_EventCtl.StopPSO(channel);
    }
    std::cerr << "Interval PSO setup failed\n";
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 9;
posCommand.target = 610;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(9);
}
int cleanupRet = 0;
for (unsigned int channel = 0; channel < 3; ++channel) {
    const int channelRet = Wmx3Lib_EventCtl.StopPSO(channel);
    if (cleanupRet == 0) {
        cleanupRet = channelRet;
    }
}
if (ret != 0 || cleanupRet != 0) {
    std::cerr << "Interval PSO motion or cleanup failed\n";
    return;
}

//``


// Write C++ code to set the feedback parameters for Axis 0. Set‘In Pos Width’to 1000,‘In Pos Width2’to 1000,‘In Pos Width3’to 1000,‘In Pos Width4’to 1000,‘In Pos Width5’to 1000,‘Velocity Monitor Source’to UseVelocityFeedback,‘Pos Set Width’to 1000,‘Delayed Pos Set Width’to 1000,‘Delayed Pos Set Milliseconds’to 0.

const int axis = 0;
Config::FeedbackParam feedbackParam{};
int ret = Wmx3Lib_cm.config->GetFeedbackParam(axis, &feedbackParam);
if (ret != 0) {
    std::cerr << "GetFeedbackParam error code is " << ret << '\n';
    return;
}

// Modify the retrieved object so all unrelated parameters are preserved.
feedbackParam.inPosWidth = 1000;
feedbackParam.inPosWidth2 = 1000;
feedbackParam.inPosWidth3 = 1000;
feedbackParam.inPosWidth4 = 1000;
feedbackParam.inPosWidth5 = 1000;
feedbackParam.velocityMonitorSource = Config::VelocityMonitorSource::UseVelocityFeedback;
feedbackParam.posSetWidth = 1000;
feedbackParam.delayedPosSetWidth = 1000;
feedbackParam.delayedPosSetMilliseconds = 0;

Config::FeedbackParam feedbackParamError{};
ret = Wmx3Lib_cm.config->SetFeedbackParam(axis, &feedbackParam, &feedbackParamError);
if (ret != 0) {
    std::cerr << "SetFeedbackParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Homing parameters for Axis 0. Set‘Home Type’to CurrentPos,‘Home Direction’to Positive,‘Homing Velocity Slow’to 10000,‘Homing Velocity Slow Acc’to 10000,‘Homing Velocity Slow Dec’to 10000,‘Homing Velocity Fast’to 10000,‘Homing Velocity Fast Acc’to 10000,‘Homing Velocity Fast Dec’to 10000,‘Homing Reverse Distance’to 0,‘Home Shift Velocity’to 10000,‘Home Shift Acc’to 10000,‘Home Shift Dec’to 10000,‘Home Shift Distance’to 0,‘Invert HS Polarity ’to FALSE,‘Multiple Z-Pulse’to 0,‘Round Pos Cmd After Homing’to FALSE,‘Pause Mode’to FALSE,‘Max HS On At Start Reverse Distance’to 0,‘Max LS Reverse Distance’to 0,‘Z-Pulse Distance Check ’to 0,‘Home Position’to 0,‘Gantry Homing Use Slave HS’to FALSE,‘Gantry Homing Use Slave LS’to FALSE,‘Gantry Homing Use Slave Z-Pulse’to FALSE,‘Gantry Homing Use Slave Touch Probe’to FALSE,‘Gantry Homing Use Slave Mechanical End’to FALSE,‘Gantry Homing Retain Sync Offset’to FALSE,‘Immediate Stop at LS’to FALSE,‘Mechanical End Detection Pos Diff ’to 0,‘Mechanical End Detection Time Milliseconds’to 0,‘Mechanical End Detection Ignore LS’to FALSE,‘Mechanical End Detection First Torque Limit’to 0,‘Mechanical End Detection Second Torque Limit’to 0,‘Open Loop Homing’to FALSE,‘Clear Home Done On Servo Off’to FALSE,‘Clear Home Done On Comm Stop’to True.

const int axis = 0;
Config::HomeParam homeParam{};
int ret = Wmx3Lib_cm.config->GetHomeParam(axis, &homeParam);
if (ret != 0) {
    std::cerr << "GetHomeParam error code is " << ret << '\n';
    return;
}

homeParam.homeType = Config::HomeType::CurrentPos;
homeParam.homeDirection = Config::HomeDirection::Positive;
homeParam.homingVelocitySlow = 10000;
homeParam.homingVelocitySlowAcc = 10000;
homeParam.homingVelocitySlowDec = 10000;
homeParam.homingVelocityFast = 10000;
homeParam.homingVelocityFastAcc = 10000;
homeParam.homingVelocityFastDec = 10000;
homeParam.homingReverseDistance = 0;
homeParam.homeShiftVelocity = 10000;
homeParam.homeShiftAcc = 10000;
homeParam.homeShiftDec = 10000;
homeParam.homeShiftDistance = 0;
homeParam.invertHSPolarity = false;
homeParam.multipleZPulse = 0;
homeParam.roundPosCmdAfterHoming = false;
homeParam.pauseMode = false;
homeParam.maxHSOnAtStartReverseDistance = 0;
homeParam.maxLSReverseDistance = 0;
homeParam.zPulseDistanceCheck = 0;
homeParam.homePosition = 0;
homeParam.gantryHomingUseSlaveHS = false;
homeParam.gantryHomingUseSlaveLS = false;
homeParam.gantryHomingUseSlaveZPulse = false;
homeParam.gantryHomingUseSlaveTouchProbe = false;
homeParam.gantryHomingUseSlaveMechanicalEnd = false;
homeParam.gantryHomingRetainSyncOffset = false;
homeParam.immediateStopAtLS = false;
homeParam.mechanicalEndDetectionPosDiff = 0;
homeParam.mechanicalEndDetectionTimeMilliseconds = 0;
homeParam.mechanicalEndDetectionIgnoreLS = false;
homeParam.mechanicalEndDetectionFirstTorqueLimit = 0;
homeParam.mechanicalEndDetectionSecondTorqueLimit = 0;
homeParam.openLoopHoming = false;
homeParam.clearHomeDoneOnServoOff = false;
homeParam.clearHomeDoneOnCommStop = true;

Config::HomeParam homeParamError{};
ret = Wmx3Lib_cm.config->SetHomeParam(axis, &homeParam, &homeParamError);
if (ret != 0) {
    std::cerr << "SetHomeParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Limit parameters for Axis 0. Set‘LS Type’to None,‘Positive LS Type’to None,‘Negative LS Type’to None,‘Invert Positive LS Polarity’to FALSE,‘Invert Negative LS Polarity’to FALSE,‘Near LS Type’to None,‘Near Positive LS Type’to None,‘Near Negative LS Type’to None,‘Near Positive LS Byte’to 0,‘Near Positive LS Bit’to 0,‘Invert Near Positive LS Polarity’to False,‘Near Negative LS Byte’to 0,‘Near Negative LS Bit’to 0,‘Invert Near Negative LS Polarity’to False,‘External LS Type’to None,‘External Positive LS Type’to None,‘External Negative LS Type’to None,‘External Positive LS Byte’to 0,‘Near Positive LS Bit’to 0,‘Invert External Positive LS Polarity’to False,‘External Positive LS Byte’to 0,‘External Negative LS Bit’to 0,‘Invert External Negative LS Polarity’to False,‘Soft Limit Type’to None,‘Positive Soft Limit Type’to None,‘Negative Soft Limit Type’to None,‘Soft Limit Positive Pos’to 0,‘Soft Limit Negative Pos’to 0,‘LS Dec’to 10000,‘LS Slow Dec’to 10000,‘All LS During Homing 'to 10000,‘LS Direction’to Normal.

const int axis = 0;
Config::LimitParam limitParam{};
int ret = Wmx3Lib_cm.config->GetLimitParam(axis, &limitParam);
if (ret != 0) {
    std::cerr << "GetLimitParam error code is " << ret << '\n';
    return;
}

const auto noLimitAction = Config::LimitSwitchType::None;
limitParam.lsType = noLimitAction;
limitParam.positiveLSType = noLimitAction;
limitParam.negativeLSType = noLimitAction;
limitParam.invertPositiveLSPolarity = false;
limitParam.invertNegativeLSPolarity = false;
limitParam.nearLSType = noLimitAction;
limitParam.nearPositiveLSType = noLimitAction;
limitParam.nearNegativeLSType = noLimitAction;
limitParam.nearPositiveLSByte = 0;
limitParam.nearPositiveLSBit = 0;
limitParam.invertNearPositiveLSPolarity = false;
limitParam.nearNegativeLSByte = 0;
limitParam.nearNegativeLSBit = 0;
limitParam.invertNearNegativeLSPolarity = false;
limitParam.externalLSType = noLimitAction;
limitParam.externalPositiveLSType = noLimitAction;
limitParam.externalNegativeLSType = noLimitAction;
limitParam.externalPositiveLSByte = 0;
limitParam.externalPositiveLSBit = 0;
limitParam.invertExternalPositiveLSPolarity = false;
limitParam.externalNegativeLSByte = 0;
limitParam.externalNegativeLSBit = 0;
limitParam.invertExternalNegativeLSPolarity = false;
limitParam.softLimitType = noLimitAction;
limitParam.positiveSoftLimitType = noLimitAction;
limitParam.negativeSoftLimitType = noLimitAction;
limitParam.softLimitPositivePos = 0;
limitParam.softLimitNegativePos = 0;
limitParam.lsDec = 10000;
limitParam.lsSlowDec = 10000;
// Source correction: All LS During Homing is a bool in the native API, not a numeric deceleration.
limitParam.allLSDuringHoming = false;
limitParam.lsDirection = Config::LimitSwitchDirection::Normal;

Config::LimitParam limitParamError{};
ret = Wmx3Lib_cm.config->SetLimitParam(axis, &limitParam, &limitParamError);
if (ret != 0) {
    std::cerr << "SetLimitParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Motion parameters for Axis 0. Set‘Quick Stop Dec’to 100000,‘Prohibit Overtravel’to ChangeDeceleration,‘Linear Intpl Override Type’to FastBlending,‘Linear Intpl Override Smooth Percent’to 30,‘Circular Intpl Override Type’to FALSE,‘Interrupted Intpl Use Quick Stop’to FALSE,‘Single Turn Reduce To Half Turn’to TRUE,‘Enable Global Starting Velocity’to FALSE,‘Global Starting Velocity ’to 0,‘Enable Global End Velocity’to FALSE,‘Enable Global End Velocity’to FALSE,‘ Global End Velocity’to 0,‘Enable Global Min Velocity’to FALSE,‘Global Min Velocity’to 0,‘Enable Global Moving Average Profile Time Milliseconds’to FALSE,‘Global Moving Average Profile Time Milliseconds’to 0,‘API Wait Until Motion Start’to TRUE,‘Linear Intpl Profile Calc Mode’to AxisLimit,

const int axis = 0;
Config::MotionParam motionParam{};
int ret = Wmx3Lib_cm.config->GetMotionParam(axis, &motionParam);
if (ret != 0) {
    std::cerr << "GetMotionParam error code is " << ret << '\n';
    return;
}

motionParam.quickStopDec = 100000;
motionParam.prohibitOvertravel = Config::ProhibitOvertravelType::ChangeDeceleration;
motionParam.linearIntplOverrideType = Config::LinearIntplOverrideType::FastBlending;
motionParam.linearIntplOverrideSmoothPercent = 30;
// Source correction: Circular Intpl Override Type is an enum with no false value.
motionParam.circularIntplOverrideType = Config::CircularIntplOverrideType::FastBlending;
motionParam.interruptedIntplUseQuickStop = false;
motionParam.singleTurnReduceToHalfTurn = true;
motionParam.enableGlobalStartingVelocity = false;
motionParam.globalStartingVelocity = 0;
motionParam.enableGlobalEndVelocity = false;
motionParam.globalEndVelocity = 0;
motionParam.enableGlobalMinVelocity = false;
motionParam.globalMinVelocity = 0;
motionParam.enableGlobalMovingAverageProfileTimeMilliseconds = false;
motionParam.globalMovingAverageProfileTimeMilliseconds = 0;
motionParam.apiWaitUntilMotionStart = true;
motionParam.linearIntplProfileCalcMode = Config::LinearIntplProfileCalcMode::AxisLimit;

Config::MotionParam motionParamError{};
ret = Wmx3Lib_cm.config->SetMotionParam(axis, &motionParam, &motionParamError);
if (ret != 0) {
    std::cerr << "SetMotionParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Alarm parameters for Axis 0. Set‘Following Error Stopped’to 0,‘Following Error Moving’to 0, ‘Following Error Type ’to NoAction,‘Velocity Following Error Stopped’to 0, ‘Velocity Following Error Stopped Milliseconds ’to 0,‘Velocity Following Error Moving’to 0,‘Velocity Following Error Moving Milliseconds ’to 0,‘Velocity Following Error Type’to NoAction,‘Servo Off During Amp Alarm’to TRUE,‘Servo On Following Error’to 0.

const int axis = 0;
Config::AlarmParam alarmParam{};
int ret = Wmx3Lib_cm.config->GetAlarmParam(axis, &alarmParam);
if (ret != 0) {
    std::cerr << "GetAlarmParam error code is " << ret << '\n';
    return;
}

alarmParam.followingErrorStopped = 0;
alarmParam.followingErrorMoving = 0;
alarmParam.followingErrorType = Config::FollowingErrorAlarmType::NoAction;
alarmParam.velocityFollowingErrorStopped = 0;
alarmParam.velocityFollowingErrorStoppedMilliseconds = 0;
alarmParam.velocityFollowingErrorMoving = 0;
alarmParam.velocityFollowingErrorMovingMilliseconds = 0;
alarmParam.velocityFollowingErrorType = Config::VelocityFollowingErrorAlarmType::NoAction;
alarmParam.servoOffDuringAmpAlarm = true;
// Source correction: retain the requested value instead of the copied 10000.
alarmParam.servoOnFollowingError = 0;

Config::AlarmParam alarmParamError{};
ret = Wmx3Lib_cm.config->SetAlarmParam(axis, &alarmParam, &alarmParamError);
if (ret != 0) {
    std::cerr << "SetAlarmParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Sync parameters for Axis 0. Set‘In Sync Width’to 0,‘Sync Gain ’to 0,‘Sync Compensation Mode’to VelocityOffset,‘Master Desync Type’to NoAction,‘Master Desync Dec’to 10000,‘Slave Desync Type’to NoAction,‘Slave Desync Dec’to 10000,‘Match Pos’to FALSE.

const int axis = 0;
Config::SyncParam syncParam{};
int ret = Wmx3Lib_cm.config->GetSyncParam(axis, &syncParam);
if (ret != 0) {
    std::cerr << "GetSyncParam error code is " << ret << '\n';
    return;
}

syncParam.inSyncWidth = 0;
syncParam.syncGain = 0;
syncParam.syncCompensationMode = Config::SyncCompensationMode::VelocityOffset;
syncParam.masterDesyncType = Config::MasterDesyncType::NoAction;
syncParam.masterDesyncDec = 10000;
syncParam.slaveDesyncType = Config::SlaveDesyncType::NoAction;
syncParam.slaveDesyncDec = 10000;
syncParam.matchPos = false;

Config::SyncParam syncParamError{};
ret = Wmx3Lib_cm.config->SetSyncParam(axis, &syncParam, &syncParamError);
if (ret != 0) {
    std::cerr << "SetSyncParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Flight Recorder parameters for Axis 0. Set‘Enable Flight Recorder’to TRUE,‘Flight Recorder Time Stamp’to FALSE,‘Collect Axis Flight Recorder Data’to TRUE,‘Trigger Flight Recorder On Amp Alarm’to TRUE.

const int axis = 0;
Config::FlightRecorderParam flightRecorderParam{};
int ret = Wmx3Lib_cm.config->GetFlightRecorderParam(&flightRecorderParam);
if (ret != 0) {
    std::cerr << "GetFlightRecorderParam error code is " << ret << '\n';
    return;
}

flightRecorderParam.enableFlightRecorder = true;
// Source correction: the prompt requires the time stamp to be disabled.
flightRecorderParam.flightRecorderTimeStamp = false;
flightRecorderParam.collectAxisFlightRecorderData[axis] = true;
flightRecorderParam.triggerFlightRecorderOnAmpAlarm = true;

Config::FlightRecorderParam flightRecorderParamError{};
ret = Wmx3Lib_cm.config->SetFlightRecorderParam(
    &flightRecorderParam, &flightRecorderParamError);
if (ret != 0) {
    std::cerr << "SetFlightRecorderParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Emergency Stop parameters for Axis 0. Set‘E-Stop Dec’to 100000,‘Enable E-Stop Signal’to FALSE,‘E-Stop Signal Source’to Input,‘E-Stop Signal Level’to Level1,‘Invert E-Stop Signal Polarity’to FALSE,‘E-Stop Signal Byte Address’to 0,‘E-Stop Signal Bit Address’to 0,‘Enable E-Stop Status Signal’to FALSE,‘E-Stop Status Signal Destination’to FALSE,‘Invert E-Stop Status Signal Polarity’to FALSE,‘E-Stop Status Signal Byte Address’to 0,‘E-Stop Status Signal Bit Address’to 0,‘E-Stop Level 1 Type’to Dec.

const int axis = 0;
Config::EmergencyStopParam emergencyStopParam{};
int ret = Wmx3Lib_cm.config->GetEmergencyStopParam(&emergencyStopParam);
if (ret != 0) {
    std::cerr << "GetEmergencyStopParam error code is " << ret << '\n';
    return;
}

emergencyStopParam.eStopDec[axis] = 100000;
emergencyStopParam.enableEStopSignal = false;
emergencyStopParam.eStopSignalSource = Config::EStopSignalSource::Input;
emergencyStopParam.eStopSignalLevel = EStopLevel::Level1;
emergencyStopParam.invertEStopSignalPolarity = false;
emergencyStopParam.eStopSignalByteAddress = 0;
emergencyStopParam.eStopSignalBitAddress = 0;
emergencyStopParam.enableEStopStatusSignal = false;
// Source correction: this native field is an enum, not a bool; Output is the I/O destination.
emergencyStopParam.eStopStatusSignalDestination =
    Config::EStopStatusSignalDestination::Output;
emergencyStopParam.invertEStopStatusSignalPolarity = false;
emergencyStopParam.eStopStatusSignalByteAddress = 0;
emergencyStopParam.eStopStatusSignalBitAddress = 0;
emergencyStopParam.eStopLevel1Type = Config::EStopLevel1Type::Dec;

Config::EmergencyStopParam emergencyStopParamError{};
ret = Wmx3Lib_cm.config->SetEmergencyStopParam(
    &emergencyStopParam, &emergencyStopParamError);
if (ret != 0) {
    std::cerr << "SetEmergencyStopParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to set the Axis parameters for Axis 0. Set‘Axis Command Mode’to Position,‘Gear Ratio Numerator’to 1,‘Gear Ratio Denominator’to 1,‘Single Turn Mode ’to FALSE,‘Single Turn Encoder Count’to 65536,‘Max Trq Limit’to 300,‘Negative Trq Limit ’to 300,‘Positive Trq Limit’to 300,‘Axis Unit’to 0,‘Axis Polarity’to 1,‘Max Motor Speed’to 3000,‘Absolute Encoder Mode’to FALSE,‘Absolute Encoder Home Offset’to 0,‘Encoder Range Mode’to FALSE,‘Encoder Range Low’to 0,‘Encoder Range High’to 0.

const int axis = 0;
Config::AxisParam axisParam{};
int ret = Wmx3Lib_cm.config->GetAxisParam(&axisParam);
if (ret != 0) {
    std::cerr << "GetAxisParam error code is " << ret << '\n';
    return;
}

// AxisParam contains one array entry per axis.
axisParam.axisCommandMode[axis] = AxisCommandMode::Position;
axisParam.gearRatioNumerator[axis] = 1;
axisParam.gearRatioDenominator[axis] = 1;
axisParam.singleTurnMode[axis] = false;
axisParam.singleTurnEncoderCount[axis] = 65536;
axisParam.maxTrqLimit[axis] = 300;
axisParam.negativeTrqLimit[axis] = 300;
axisParam.positiveTrqLimit[axis] = 300;
axisParam.axisUnit[axis] = 0;
axisParam.axisPolarity[axis] = 1;
// Source correction: set Max Motor Speed instead of overwriting Axis Polarity.
axisParam.maxMotorSpeed[axis] = 3000;
axisParam.absoluteEncoderMode[axis] = false;
axisParam.absoluteEncoderHomeOffset[axis] = 0;
axisParam.encoderRangeMode[axis] = false;
axisParam.encoderRangeLow[axis] = 0;
axisParam.encoderRangeHigh[axis] = 0;

Config::AxisParam axisParamError{};
ret = Wmx3Lib_cm.config->SetAxisParam(&axisParam, &axisParamError);
if (ret != 0) {
    std::cerr << "SetAxisParam error code is " << ret << '\n';
    return;
}

//``


// Write C++ code to get the System status for the entire system. Get the system status of 'Invalid License Error', 'Engine State', 'Number of Interrupts', 'Emergency Stop', 'Emergency Stop Level' for the entire system. Get the system status of 'Cycle Time Milliseconds' and 'Cycle Counter' for Master 0.
// Axes = [0]

// Read one coherent system-status snapshot from the engine.
CoreMotionStatus status{};
const int ret = Wmx3Lib_cm.GetStatus(&status);
if (ret != 0) {
    std::cerr << "GetStatus error code is " << ret << '\n';
    return;
}

const int master = 0;
std::cout << std::boolalpha
          << "Invalid License Error : " << status.invalidLicenseError << '\n'
          << "Engine State : " << static_cast<int>(status.engineState) << '\n'
          << "Number of Interrupts : " << status.numOfInterrupts << '\n'
          << "Cycle Time Milliseconds : " << status.cycleTimeMilliseconds[master] << '\n'
          << "Cycle Counter : " << status.cycleCounter[master] << '\n'
          << "Emergency Stop : " << status.emergencyStop << '\n'
          << "Emergency Stop Level : "
          << static_cast<int>(status.emergencyStopLevel) << '\n';

//``


// Write C++ code to get the Axis status for Axis 0. Get the axis status of 'Servo On', 'Servo Offline', 'Amp Alarm', 'Amp Alarm Code', 'Master Axis', 'Second Master Axis', 'Pos Cmd', 'Actual Pos', 'Comp Pos Cmd', 'Comp Actual Pos', 'Sync Pos Cmd', 'Sync Actual Pos', 'Encoder Command', 'Encoder Feedback', 'Accumulated Encoder Feedback', 'Velocity Cmd', 'Actual Velocity', 'Velocity Lag', 'Torque Cmd', 'Actual Torque', 'Actual Following Error', 'Compensation / Pitch Error Compensation', 'Compensation / Pitch Error Compensation 2D', 'Compensation / Backlash Compensation', 'Compensation / Total Pos Compensation', 'Axis Supported Function / Pos Feedback Support', 'Axis Supported Function / Pos Command Support', 'Axis Supported Function / Velocity Feedback Support', 'Axis Supported Function / Velocity Command Support', 'Axis Supported Function / Velocity Offset Support', 'Axis Supported Function / Trq Feedback Support', 'Axis Supported Function / Trq Command Support', 'Axis Supported Function / Max Trq Limit Support', 'Axis Supported Function / Positive Trq Limit Support', 'Axis Supported Function / Negative Trq Limit Support', 'Axis Supported Function / Max Motor Speed Support', 'Op State', 'Detail Op State', 'Axis Command Mode', 'Axis Command Mode Feedback', 'Axis Sync Mode', 'Sync Offset', 'Sync Phase Offset', 'Sync Gear Ratio', 'Profile Total Milliseconds', 'Profile Acc Milliseconds', 'Profile Cruise Milliseconds', 'Profile Dec Milliseconds', 'Profile Remaining Milliseconds', 'Profile Completed Milliseconds', 'Profile Target Pos', 'Profile Total Distance', 'Profile Remaining Distance', 'Profile Completed Distance', 'Intpl Velocity', 'Intpl Segment', 'Following Error Alarm', 'Command Ready', 'Waiting for Trigger', 'Motion Paused', 'Motion Complete', 'Exec Superimposed Motion', 'Cmd Acc', 'Acc Flag', 'Dec Flag', 'In Pos', 'In Pos 2', 'In Pos 3', 'In Pos 4', 'In Pos 5', 'Cmd Distribution End', 'Pos Set', 'Delayed Pos Set', 'Cmd Distribution End Delayed Pos Set Diff', 'Positive LS', 'Negative LS', 'Near Positive LS', 'Near Negative LS', 'External Positive LS', 'External Negative LS', 'Positive Soft Limit', 'Negative Soft Limit', 'Home State', 'Home Error', 'Home Offset', 'Home Switch', 'Home Done', 'Home Paused', 'Cmd Pos To Fb Pos Flag', 'Single Turn Counter', 'User Offset', 'User Offset Pos Cmd', 'User Offset Actual Pos', 'User Velocity Offset', 'User Torque Offset', 'Vibration Pos Min', 'Vibration Pos Max', 'Vibration Pos Average', 'Vibration Vel Min', 'Vibration Vel Max', 'Vibration Vel Average', 'Vibration Trq Min', 'Vibration Trq Max', 'Vibration Trq Average' for Axis 0.

const int axis = 0;
CoreMotionStatus coreStatus{};
const int ret = Wmx3Lib_cm.GetStatus(&coreStatus);
if (ret != 0) {
    std::cerr << "GetStatus error code is " << ret << '\n';
    return;
}

// The C++ status is the per-axis entry in the fixed axesStatus array.
const CoreMotionAxisStatus &s = coreStatus.axesStatus[axis];
std::cout << std::boolalpha;
#define PRINT_STATUS(label, value) std::cout << label << " : " << (value) << '\n'
PRINT_STATUS("Servo On", s.servoOn);
PRINT_STATUS("Servo Offline", s.servoOffline);
PRINT_STATUS("Amp Alarm", s.ampAlarm);
PRINT_STATUS("Amp Alarm Code", s.ampAlarmCode);
PRINT_STATUS("Master Axis", s.masterAxis);
PRINT_STATUS("Second Master Axis", s.secondMasterAxis);
PRINT_STATUS("Pos Cmd", s.posCmd);
PRINT_STATUS("Actual Pos", s.actualPos);
PRINT_STATUS("Comp Pos Cmd", s.compPosCmd);
PRINT_STATUS("Comp Actual Pos", s.compActualPos);
PRINT_STATUS("Sync Pos Cmd", s.syncPosCmd);
PRINT_STATUS("Sync Actual Pos", s.syncActualPos);
PRINT_STATUS("Encoder Command", s.encoderCommand);
PRINT_STATUS("Encoder Feedback", s.encoderFeedback);
PRINT_STATUS("Accumulated Encoder Feedback", s.accumulatedEncoderFeedback);
PRINT_STATUS("Velocity Cmd", s.velocityCmd);
PRINT_STATUS("Actual Velocity", s.actualVelocity);
PRINT_STATUS("Velocity Lag", s.velocityLag);
PRINT_STATUS("Torque Cmd", s.torqueCmd);
PRINT_STATUS("Actual Torque", s.actualTorque);
PRINT_STATUS("Actual Following Error", s.actualFollowingError);
PRINT_STATUS("Compensation / Pitch Error Compensation",
             s.compensation.pitchErrorCompensation);
PRINT_STATUS("Compensation / Pitch Error Compensation 2D",
             s.compensation.pitchErrorCompensation2D);
PRINT_STATUS("Compensation / Backlash Compensation",
             s.compensation.backlashCompensation);
PRINT_STATUS("Compensation / Total Pos Compensation",
             s.compensation.totalPosCompensation);
PRINT_STATUS("Axis Supported Function / Pos Feedback Support",
             s.axisSupportedFunction.posFeedbackSupport);
PRINT_STATUS("Axis Supported Function / Pos Command Support",
             s.axisSupportedFunction.posCommandSupport);
PRINT_STATUS("Axis Supported Function / Velocity Feedback Support",
             s.axisSupportedFunction.velocityFeedbackSupport);
PRINT_STATUS("Axis Supported Function / Velocity Command Support",
             s.axisSupportedFunction.velocityCommandSupport);
PRINT_STATUS("Axis Supported Function / Velocity Offset Support",
             s.axisSupportedFunction.velocityOffsetSupport);
PRINT_STATUS("Axis Supported Function / Trq Feedback Support",
             s.axisSupportedFunction.trqFeedbackSupport);
PRINT_STATUS("Axis Supported Function / Trq Command Support",
             s.axisSupportedFunction.trqCommandSupport);
PRINT_STATUS("Axis Supported Function / Max Trq Limit Support",
             s.axisSupportedFunction.maxTrqLimitSupport);
PRINT_STATUS("Axis Supported Function / Positive Trq Limit Support",
             s.axisSupportedFunction.positiveTrqLimitSupport);
PRINT_STATUS("Axis Supported Function / Negative Trq Limit Support",
             s.axisSupportedFunction.negativeTrqLimitSupport);
PRINT_STATUS("Axis Supported Function / Max Motor Speed Support",
             s.axisSupportedFunction.maxMotorSpeedSupport);
PRINT_STATUS("Op State", static_cast<int>(s.opState));
PRINT_STATUS("Detail Op State", static_cast<int>(s.detailOpState));
PRINT_STATUS("Axis Command Mode", static_cast<int>(s.axisCommandMode));
PRINT_STATUS("Axis Command Mode Feedback",
             static_cast<int>(s.axisCommandModeFeedback));
PRINT_STATUS("Axis Sync Mode", static_cast<int>(s.axisSyncMode));
PRINT_STATUS("Sync Offset", s.syncOffset);
PRINT_STATUS("Sync Phase Offset", s.syncPhaseOffset);
PRINT_STATUS("Sync Gear Ratio", s.syncGearRatio);
PRINT_STATUS("Profile Total Milliseconds", s.profileTotalMilliseconds);
PRINT_STATUS("Profile Acc Milliseconds", s.profileAccMilliseconds);
PRINT_STATUS("Profile Cruise Milliseconds", s.profileCruiseMilliseconds);
PRINT_STATUS("Profile Dec Milliseconds", s.profileDecMilliseconds);
PRINT_STATUS("Profile Remaining Milliseconds", s.profileRemainingMilliseconds);
PRINT_STATUS("Profile Completed Milliseconds", s.profileCompletedMilliseconds);
PRINT_STATUS("Profile Target Pos", s.profileTargetPos);
PRINT_STATUS("Profile Total Distance", s.profileTotalDistance);
PRINT_STATUS("Profile Remaining Distance", s.profileRemainingDistance);
PRINT_STATUS("Profile Completed Distance", s.profileCompletedDistance);
PRINT_STATUS("Intpl Velocity", s.intplVelocity);
PRINT_STATUS("Intpl Segment", s.intplSegment);
PRINT_STATUS("Following Error Alarm", s.followingErrorAlarm);
PRINT_STATUS("Command Ready", s.commandReady);
PRINT_STATUS("Waiting for Trigger", s.waitingForTrigger);
PRINT_STATUS("Motion Paused", s.motionPaused);
PRINT_STATUS("Motion Complete", s.motionComplete);
PRINT_STATUS("Exec Superimposed Motion", s.execSuperimposedMotion);
PRINT_STATUS("Cmd Acc", s.cmdAcc);
PRINT_STATUS("Acc Flag", s.accFlag);
PRINT_STATUS("Dec Flag", s.decFlag);
PRINT_STATUS("In Pos", s.inPos);
PRINT_STATUS("In Pos 2", s.inPos2);
PRINT_STATUS("In Pos 3", s.inPos3);
PRINT_STATUS("In Pos 4", s.inPos4);
PRINT_STATUS("In Pos 5", s.inPos5);
PRINT_STATUS("Cmd Distribution End", s.cmdDistributionEnd);
PRINT_STATUS("Pos Set", s.posSet);
PRINT_STATUS("Delayed Pos Set", s.delayedPosSet);
PRINT_STATUS("Cmd Distribution End Delayed Pos Set Diff",
             s.cmdDistributionEndDelayedPosSetDiff);
PRINT_STATUS("Positive LS", s.positiveLS);
PRINT_STATUS("Negative LS", s.negativeLS);
PRINT_STATUS("Near Positive LS", s.nearPositiveLS);
PRINT_STATUS("Near Negative LS", s.nearNegativeLS);
PRINT_STATUS("External Positive LS", s.externalPositiveLS);
PRINT_STATUS("External Negative LS", s.externalNegativeLS);
PRINT_STATUS("Positive Soft Limit", s.positiveSoftLimit);
PRINT_STATUS("Negative Soft Limit", s.negativeSoftLimit);
PRINT_STATUS("Home State", static_cast<int>(s.homeState));
PRINT_STATUS("Home Error", static_cast<int>(s.homeError));
PRINT_STATUS("Home Offset", s.homeOffset);
PRINT_STATUS("Home Switch", s.homeSwitch);
PRINT_STATUS("Home Done", s.homeDone);
PRINT_STATUS("Home Paused", s.homePaused);
PRINT_STATUS("Cmd Pos To Fb Pos Flag", s.cmdPosToFbPosFlag);
PRINT_STATUS("Single Turn Counter", s.singleTurnCounter);
PRINT_STATUS("User Offset", s.userOffset);
PRINT_STATUS("User Offset Pos Cmd", s.userOffsetPosCmd);
PRINT_STATUS("User Offset Actual Pos", s.userOffsetActualPos);
PRINT_STATUS("User Velocity Offset", s.userVelocityOffset);
PRINT_STATUS("User Torque Offset", s.userTorqueOffset);
PRINT_STATUS("Vibration Pos Min", s.vibrationPosMin);
PRINT_STATUS("Vibration Pos Max", s.vibrationPosMax);
PRINT_STATUS("Vibration Pos Average", s.vibrationPosAvg);
PRINT_STATUS("Vibration Vel Min", s.vibrationVelMin);
PRINT_STATUS("Vibration Vel Max", s.vibrationVelMax);
PRINT_STATUS("Vibration Vel Average", s.vibrationVelAvg);
PRINT_STATUS("Vibration Trq Min", s.vibrationTrqMin);
PRINT_STATUS("Vibration Trq Max", s.vibrationTrqMax);
PRINT_STATUS("Vibration Trq Average", s.vibrationTrqAvg);
#undef PRINT_STATUS

//``



// SDK 3.7 project revision. This legacy snippet is superseded.
// Parameterized C++ usage and lifecycle: wmx3_kb/grep_docs/guide/sdk37-compat/buffer.md


//``
```
