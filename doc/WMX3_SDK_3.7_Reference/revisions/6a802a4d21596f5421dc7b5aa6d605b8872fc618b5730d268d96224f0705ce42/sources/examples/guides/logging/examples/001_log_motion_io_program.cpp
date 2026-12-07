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

