#include "AdvancedMotionApi.h"
#include "ApiBufferApi.h"
#include "CompensationApi.h"
#include "CoreMotionApi.h"
#include "CyclicBufferApi.h"
#include "EventApi.h"
#include "IOApi.h"
#include "LogApi.h"
#include "UserMemoryApi.h"
#include "WMX3Api.h"

#include <algorithm>
#include <chrono>
#include <cctype>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <filesystem>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <string_view>
#include <thread>
#include <vector>

// <TASK_INCLUDES>
// </TASK_INCLUDES>

// WMX3 3.6u1 native C++17 task template.
//
// The generated TASK_BODY is a snippet, not a complete program. It runs inside
// RunTask(), where Wmx3Lib, Wmx3Lib_cm, and WMX3Log are in scope. Returning
// early from the snippet leaves the task in the failed state.
// The receiver compiles this complete file as Program.cpp.

using namespace wmx3Api;

namespace {

constexpr char DefaultWmx3Path[] = "C:\\Program Files\\SoftServo\\WMX3";
constexpr char DeviceName[] = "MCCoderCppTask";
constexpr unsigned int CommunicationTimeoutMs = 60000u;
constexpr int ServoStateTimeoutMs = 5000;
constexpr unsigned int HomingTimeoutMs = 60000u;
constexpr unsigned int LogChannel = 0u;
constexpr unsigned int LogSamplingPeriodInCycles = 1u;
// Zero means "collect until StopLog" in WMX3 3.6u1.
constexpr unsigned int LogSamplingTimeMilliseconds = 0u;
constexpr unsigned int LogPrecision = 3u;
constexpr char DefaultLogFileName[] = "wmx3_task_log.txt";

struct IoBitAddress {
    int byte;
    int bit;
};

// <TASK_METADATA>
const std::vector<int> Axes{2};
const std::vector<IoBitAddress> IOInputs{};
const std::vector<IoBitAddress> IOOutputs{{3, 0}, {3, 1}, {3, 2}};
// </TASK_METADATA>

// Keep these names stable: converted WMX3 C++ task snippets use them directly.
// Wmx3Lib is declared first and is therefore destroyed after Wmx3Lib_cm and
// WMX3Log.
WMX3Api Wmx3Lib;
CoreMotion Wmx3Lib_cm{&Wmx3Lib};
Log WMX3Log{&Wmx3Lib};

std::vector<unsigned char> ServoEnabledByProgram(Axes.size(), 0u);
bool deviceCreated = false;
bool communicationStartRequested = false;
bool communicationStarted = false;
bool logConfigured = false;
bool logStarted = false;
bool taskSucceeded = false;

template <typename Module>
std::string ApiErrorText(int errorCode) {
    char buffer[512]{};
    Module::ErrorToString(
        errorCode,
        buffer,
        static_cast<unsigned int>(sizeof(buffer)));
    return buffer[0] == '\0' ? "unknown WMX3 error" : std::string(buffer);
}

template <typename Module>
void CheckApi(int errorCode, const std::string& operation) {
    if (errorCode == 0) {
        return;
    }
    throw std::runtime_error(
        operation + " failed: " + std::to_string(errorCode) + ": " +
        ApiErrorText<Module>(errorCode));
}

void CheckWmx3(int errorCode, const std::string& operation) {
    CheckApi<WMX3Api>(errorCode, operation);
}

void CheckCoreMotion(int errorCode, const std::string& operation) {
    CheckApi<CoreMotion>(errorCode, operation);
}

void CheckLog(int errorCode, const std::string& operation) {
    CheckApi<Log>(errorCode, operation);
}

template <typename Module>
void ReportCleanupError(int errorCode, const char* operation) noexcept {
    if (errorCode == 0) {
        return;
    }
    char buffer[512]{};
    Module::ErrorToString(
        errorCode,
        buffer,
        static_cast<unsigned int>(sizeof(buffer)));
    std::cerr << operation << " cleanup failed: " << errorCode;
    if (buffer[0] != '\0') {
        std::cerr << ": " << buffer;
    }
    std::cerr << '\n';
}

void ValidateTaskMetadata() {
    std::set<int> uniqueAxes;
    for (const int axis : Axes) {
        if (axis < 0 || axis >= constants::maxAxes) {
            throw std::out_of_range(
                "Axis " + std::to_string(axis) +
                " is outside the WMX3 axis range.");
        }
        if (!uniqueAxes.insert(axis).second) {
            throw std::invalid_argument(
                "Axis " + std::to_string(axis) +
                " appears more than once in TASK_METADATA.");
        }
    }

    const auto validateIo = [](const std::vector<IoBitAddress>& addresses,
                               const char* label) {
        for (const IoBitAddress& address : addresses) {
            if (address.byte < 0 || address.bit < 0 || address.bit > 7) {
                throw std::out_of_range(
                    std::string(label) + " contains invalid I/O address " +
                    std::to_string(address.byte) + "." +
                    std::to_string(address.bit) + ".");
            }
        }
    };
    validateIo(IOInputs, "IOInputs");
    validateIo(IOOutputs, "IOOutputs");
}

CoreMotionAxisStatus GetAxisStatus(int axis) {
    CoreMotionStatus status{};
    CheckCoreMotion(
        Wmx3Lib_cm.GetStatus(&status),
        "CoreMotion.GetStatus");
    return status.axesStatus[axis];
}

void WaitForServoState(int axis, bool expectedState, int timeoutMilliseconds) {
    const auto deadline =
        std::chrono::steady_clock::now() +
        std::chrono::milliseconds(timeoutMilliseconds);
    while (std::chrono::steady_clock::now() < deadline) {
        if (GetAxisStatus(axis).servoOn == expectedState) {
            return;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(50));
    }

    throw std::runtime_error(
        "Timed out waiting for Axis " + std::to_string(axis) +
        (expectedState ? " Servo On." : " Servo Off."));
}

void ClearTaskAxisAlarms() {
    for (const int axis : Axes) {
        CheckCoreMotion(
            Wmx3Lib_cm.axisControl->ClearAxisAlarm(axis),
            "ClearAxisAlarm (Axis " + std::to_string(axis) + ")");

        bool alarmCleared = false;
        for (int retry = 0; retry <= 5; ++retry) {
            if (!GetAxisStatus(axis).ampAlarm) {
                alarmCleared = true;
                break;
            }
            CheckCoreMotion(
                Wmx3Lib_cm.axisControl->ClearAmpAlarm(axis),
                "ClearAmpAlarm (Axis " + std::to_string(axis) + ")");
            std::this_thread::sleep_for(std::chrono::milliseconds(500));
        }
        if (!alarmCleared) {
            alarmCleared = !GetAxisStatus(axis).ampAlarm;
        }
        if (!alarmCleared) {
            throw std::runtime_error(
                "Unable to clear the amplifier alarm on Axis " +
                std::to_string(axis) + ".");
        }
    }
}

void EnableTaskAxes() {
    for (std::size_t index = 0; index < Axes.size(); ++index) {
        const int axis = Axes[index];
        if (GetAxisStatus(axis).servoOn) {
            std::cout << "Axis " << axis << " is already Servo On.\n";
            continue;
        }

        CheckCoreMotion(
            Wmx3Lib_cm.axisControl->SetServoOn(axis, 1),
            "SetServoOn (Axis " + std::to_string(axis) + ")");

        // Record ownership before waiting so cleanup still attempts Servo Off
        // if the drive accepts the command but never reports Servo On.
        ServoEnabledByProgram[index] = 1u;
        WaitForServoState(axis, true, ServoStateTimeoutMs);
        std::cout << "Axis " << axis << " Servo On confirmed.\n";
    }
}

void HomeTaskAxesAtCurrentPosition() {
    for (const int axis : Axes) {
        // A short delay between Servo On and homing is required by the
        // evaluation setup.
        std::this_thread::sleep_for(std::chrono::milliseconds(100));

        // A receiver-side timeout can terminate a task before its normal
        // cleanup runs, leaving the axis in a motion operation state.  Make
        // initialization self-healing before issuing the CurrentPos home.
        CheckCoreMotion(
            Wmx3Lib_cm.motion->Stop(axis),
            "Motion.Stop recovery (Axis " + std::to_string(axis) + ")");
        CheckCoreMotion(
            Wmx3Lib_cm.motion->Wait(axis, HomingTimeoutMs),
            "Motion.Wait recovery (Axis " + std::to_string(axis) + ")");
        std::this_thread::sleep_for(std::chrono::milliseconds(50));

        Config::HomeParam homeParam{};
        CheckCoreMotion(
            Wmx3Lib_cm.config->GetHomeParam(axis, &homeParam),
            "GetHomeParam (Axis " + std::to_string(axis) + ")");

        homeParam.homeType = Config::HomeType::CurrentPos;
        Config::HomeParam homeParamError{};
        CheckCoreMotion(
            Wmx3Lib_cm.config->SetHomeParam(
                axis,
                &homeParam,
                &homeParamError),
            "SetHomeParam CurrentPos (Axis " + std::to_string(axis) + ")");

        CheckCoreMotion(
            Wmx3Lib_cm.home->StartHome(axis),
            "StartHome CurrentPos (Axis " + std::to_string(axis) + ")");
        CheckCoreMotion(
            Wmx3Lib_cm.motion->Wait(axis, HomingTimeoutMs),
            "Motion.Wait Home (Axis " + std::to_string(axis) + ")");
        std::cout << "Axis " << axis
                  << " CurrentPos homing completed.\n";
    }
}

std::string ResolveWmx3Path() {
    const char* configuredPath = std::getenv("WMX3_ROOT");
    if (configuredPath != nullptr && configuredPath[0] != '\0') {
        return configuredPath;
    }
    return DefaultWmx3Path;
}

void InitializeWmx3() {
    const std::string wmx3Path = ResolveWmx3Path();
    CheckWmx3(
        Wmx3Lib.CreateDevice(
            wmx3Path.c_str(),
            DeviceType::DeviceTypeNormal,
            CommunicationTimeoutMs),
        "CreateDevice");
    deviceCreated = true;

    CheckWmx3(Wmx3Lib.SetDeviceName(DeviceName), "SetDeviceName");

    // StartCommunication can partially start before returning an error. Track
    // the request so cleanup will still make a best-effort stop call.
    communicationStartRequested = true;
    CheckWmx3(
        Wmx3Lib.StartCommunication(CommunicationTimeoutMs),
        "StartCommunication");
    communicationStarted = true;

    CoreMotionStatus status{};
    CheckCoreMotion(
        Wmx3Lib_cm.GetStatus(&status),
        "CoreMotion.GetStatus after StartCommunication");
    if (status.engineState != EngineState::Communicating) {
        throw std::runtime_error(
            "WMX3 did not enter the Communicating engine state.");
    }


    ClearTaskAxisAlarms();
    EnableTaskAxes();
    HomeTaskAxesAtCurrentPosition();
    std::cout << "WMX3 initialization completed.\n";
}

template <std::size_t Size>
void CopyToWmx3Buffer(char (&destination)[Size], std::string_view source) {
    if (source.size() >= Size) {
        throw std::length_error("WMX3 log path component is too long.");
    }
    std::copy(source.begin(), source.end(), destination);
    destination[source.size()] = '\0';
}

std::string ResolveLogFileName(int argc, char* argv[]) {
    if (argc <= 1 || argv[1] == nullptr || argv[1][0] == '\0') {
        return DefaultLogFileName;
    }
    const std::string fileName =
        std::filesystem::path(argv[1]).filename().string();
    return fileName.empty() ? DefaultLogFileName : fileName;
}

void ConfigureCoreMotionLog() {
    if (Axes.empty()) {
        return;
    }

    CoreMotionLogInput input{};
    constexpr std::size_t AxisCapacity =
        sizeof(input.axisSelection.axis) /
        sizeof(input.axisSelection.axis[0]);
    if (Axes.size() > AxisCapacity) {
        throw std::length_error(
            "TASK_METADATA contains too many axes for CoreMotionLogInput.");
    }

    input.axisSelection.axisCount =
        static_cast<unsigned int>(Axes.size());
    for (std::size_t index = 0; index < Axes.size(); ++index) {
        input.axisSelection.axis[index] = Axes[index];
    }
    input.axisOptions.commandPos = 1;

    CheckLog(
        WMX3Log.SetLog(LogChannel, &input),
        "SetLog (CoreMotion command position)");
    logConfigured = true;
}

void ConfigureIoLog() {
    IOLogInput input{};
    constexpr std::size_t InputCapacity =
        sizeof(input.inputIOAddress) /
        sizeof(input.inputIOAddress[0]);
    constexpr std::size_t OutputCapacity =
        sizeof(input.outputIOAddress) /
        sizeof(input.outputIOAddress[0]);

    const std::size_t inputCount =
        IOInputs.empty() ? 1u : IOInputs.size();
    const std::size_t outputCount =
        IOOutputs.empty() ? 1u : IOOutputs.size();
    if (inputCount > InputCapacity || outputCount > OutputCapacity) {
        throw std::length_error(
            "TASK_METADATA contains too many I/O log addresses.");
    }

    // Match the existing evaluation logger: when no I/O is declared, log the
    // read-only 0.0 placeholder so result schemas remain comparable.
    for (std::size_t index = 0; index < inputCount; ++index) {
        const IoBitAddress address =
            IOInputs.empty() ? IoBitAddress{0, 0} : IOInputs[index];
        input.inputIOAddress[index].byte = address.byte;
        input.inputIOAddress[index].bit = address.bit;
        input.inputIOAddress[index].size = 1;
    }
    input.inputSize = static_cast<unsigned int>(inputCount);

    for (std::size_t index = 0; index < outputCount; ++index) {
        const IoBitAddress address =
            IOOutputs.empty() ? IoBitAddress{0, 0} : IOOutputs[index];
        input.outputIOAddress[index].byte = address.byte;
        input.outputIOAddress[index].bit = address.bit;
        input.outputIOAddress[index].size = 1;
    }
    input.outputSize = static_cast<unsigned int>(outputCount);

    // In the installed WMX3 3.7 SDK, IOLogInput + SetLog replaces the
    // deprecated SetIOLog API.
    CheckLog(
        WMX3Log.SetLog(LogChannel, &input),
        "SetLog (I/O)");
    logConfigured = true;
}

void StartTaskLog(int argc, char* argv[]) {
    // Stop a possibly active channel before applying this run's settings.
    WMX3Log.StopLog(LogChannel);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    LogChannelOptions option{};
    CheckLog(
        WMX3Log.GetLogOption(LogChannel, &option),
        "GetLogOption");
    option.samplingPeriodInCycles = LogSamplingPeriodInCycles;
    option.samplingTimeMilliseconds = LogSamplingTimeMilliseconds;
    option.precision = LogPrecision;
    // StopLog is asynchronous on the evaluation controller.  A task killed
    // by the receiver timeout can therefore leave channel 0 collecting for a
    // few communication cycles.  Retry only that known transient condition.
    constexpr int LogStillCollecting = 69641;
    int setOptionResult = 0;
    for (unsigned int retry = 0; retry < 20U; ++retry) {
        setOptionResult = WMX3Log.SetLogOption(LogChannel, &option);
        if (setOptionResult != LogStillCollecting) {
            break;
        }
        WMX3Log.StopLog(LogChannel);
        std::this_thread::sleep_for(std::chrono::milliseconds(50));
    }
    CheckLog(setOptionResult, "SetLogOption");

    ConfigureCoreMotionLog();
    ConfigureIoLog();

    const std::string logFileName = ResolveLogFileName(argc, argv);
    const std::string logDirectory =
        std::filesystem::current_path().string();
    LogFilePathA logFilePath{};
    CopyToWmx3Buffer(logFilePath.dirPath, logDirectory);
    CopyToWmx3Buffer(logFilePath.fileName, logFileName);
    CheckLog(
        WMX3Log.SetLogFilePath(LogChannel, &logFilePath),
        "SetLogFilePath");

    CheckLog(WMX3Log.StartLog(LogChannel), "StartLog");
    logStarted = true;
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    std::cout << "WMX3 log collection started: "
              << logFileName << '\n';
}

void StopTaskLog() {
    if (!logStarted && !logConfigured) {
        return;
    }
    const int errorCode = WMX3Log.StopLog(LogChannel);
    if (errorCode == 0) {
        logStarted = false;
        logConfigured = false;
    }
    CheckLog(errorCode, "StopLog");
    std::cout << "WMX3 log collection stopped.\n";
}

void StopTaskAxesNoThrow() noexcept {
    if (!communicationStarted) {
        return;
    }
    for (const int axis : Axes) {
        const int errorCode = Wmx3Lib_cm.motion->Stop(axis);
        if (errorCode != 0) {
            char buffer[512]{};
            CoreMotion::ErrorToString(
                errorCode,
                buffer,
                static_cast<unsigned int>(sizeof(buffer)));
            std::cerr << "Motion.Stop (Axis " << axis
                      << ") cleanup failed: " << errorCode;
            if (buffer[0] != '\0') {
                std::cerr << ": " << buffer;
            }
            std::cerr << '\n';
        }
    }
}

void DisableTaskAxesNoThrow() noexcept {
    if (!communicationStarted) {
        return;
    }
    for (std::size_t reverseIndex = Axes.size();
         reverseIndex > 0;
         --reverseIndex) {
        const std::size_t index = reverseIndex - 1;
        if (ServoEnabledByProgram[index] == 0u) {
            continue;
        }

        const int axis = Axes[index];
        const int errorCode =
            Wmx3Lib_cm.axisControl->SetServoOn(axis, 0);
        if (errorCode != 0) {
            char buffer[512]{};
            CoreMotion::ErrorToString(
                errorCode,
                buffer,
                static_cast<unsigned int>(sizeof(buffer)));
            std::cerr << "SetServoOff (Axis " << axis
                      << ") cleanup failed: " << errorCode;
            if (buffer[0] != '\0') {
                std::cerr << ": " << buffer;
            }
            std::cerr << '\n';
        } else {
            try {
                WaitForServoState(axis, false, ServoStateTimeoutMs);
            } catch (const std::exception& error) {
                std::cerr << "Wait for Servo Off (Axis " << axis
                          << ") cleanup failed: " << error.what() << '\n';
            } catch (...) {
                std::cerr << "Wait for Servo Off (Axis " << axis
                          << ") cleanup failed with an unknown error.\n";
            }
        }
        ServoEnabledByProgram[index] = 0u;
    }
}

void Cleanup() noexcept {
    if ((logStarted || logConfigured) && deviceCreated) {
        const int errorCode = WMX3Log.StopLog(LogChannel);
        ReportCleanupError<Log>(errorCode, "StopLog");
        if (errorCode == 0) {
            logStarted = false;
            logConfigured = false;
        }
    }

    StopTaskAxesNoThrow();
    DisableTaskAxesNoThrow();

    if (communicationStartRequested && deviceCreated) {
        const int errorCode =
            Wmx3Lib.StopCommunication(CommunicationTimeoutMs);
        ReportCleanupError<WMX3Api>(
            errorCode,
            "StopCommunication");
        communicationStartRequested = false;
        communicationStarted = false;
    }
    if (deviceCreated) {
        const int errorCode = Wmx3Lib.CloseDevice();
        ReportCleanupError<WMX3Api>(errorCode, "CloseDevice");
        deviceCreated = false;
    }
}

// <TASK_MEMBERS>
// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Every PSO channel successfully started here is stopped on every subsequent
// exit path. Returns 0 on success, -1 if WMX3 reports an unexpected PSO data
// count, or a native WMX3 error code.
int RunCanonicalTask90(EventControl& eventControl,
                       CoreMotion& coreMotion) {
    constexpr unsigned int channelCount = 3U;
    constexpr int pointCount = 3;
    const EventControl::ComparisonType::T comparisons[channelCount] = {
        EventControl::ComparisonType::Equal,
        EventControl::ComparisonType::PositiveDirection,
        EventControl::ComparisonType::NegativeDirection,
    };
    double comparisonValues[pointCount] = {12.0, 24.0, 36.0};

    EventControl::ComparatorSource comparator{};
    comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
    comparator.axis = 2;

    auto retryWhileSettingsApply = [](auto&& operation) {
        constexpr int settingsStillApplying = 1557;
        constexpr unsigned int maxSettingAttempts = 20U;
        int operationResult = 0;
        for (unsigned int attempt = 0;
             attempt < maxSettingAttempts;
             ++attempt) {
            operationResult = operation();
            if (operationResult != settingsStillApplying) {
                break;
            }
            if (attempt + 1U < maxSettingAttempts) {
                // WMX3 requires at least one communication cycle before the
                // next setting change. Retry only its documented transient.
                std::this_thread::sleep_for(std::chrono::milliseconds(10));
            }
        }
        return operationResult;
    };

    int result = 0;
    bool started[channelCount]{};

    for (unsigned int channel = 0;
         channel < channelCount && result == 0;
         ++channel) {
        EventControl::PSOStatus status{};
        result = eventControl.GetPSOStatus(channel, &status);
        if (result == 0 && status.enabled != 0) {
            result = retryWhileSettingsApply(
                [&]() { return eventControl.StopPSO(channel); });
            if (result == 0) {
                std::this_thread::sleep_for(std::chrono::milliseconds(10));
            }
        }

        EventControl::PSOOutput output{};
        output.outputType = EventControl::PSOOutputType::IOOutput;
        output.byteAddress = 3;
        output.bitAddress = static_cast<unsigned char>(channel);
        output.invert = 0;

        if (result == 0) {
            result = retryWhileSettingsApply([&]() {
                return eventControl.SetPSOConfig(
                    channel,
                    comparisons[channel],
                    &comparator,
                    &output,
                    0.0);
            });
        }
        if (result == 0) {
            std::this_thread::sleep_for(std::chrono::milliseconds(10));
            result = retryWhileSettingsApply([&]() {
                return eventControl.SetPSOMultipleData(
                    channel, pointCount, comparisonValues);
            });
        }

        int configuredPointCount = 0;
        if (result == 0) {
            std::this_thread::sleep_for(std::chrono::milliseconds(10));
            result = retryWhileSettingsApply([&]() {
                return eventControl.GetPSODataCount(
                    channel, &configuredPointCount);
            });
        }
        if (result == 0 && configuredPointCount != pointCount) {
            result = -1;
        }
    }

    for (unsigned int channel = 0;
         channel < channelCount && result == 0;
         ++channel) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        result = retryWhileSettingsApply(
            [&]() { return eventControl.StartPSO(channel); });
        if (result == 0) {
            started[channel] = true;
        }
    }

    Motion::PosCommand move{};
    move.axis = 2;
    move.target = 48.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1000.0;
    move.profile.acc = 10000.0;
    move.profile.dec = 10000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    if (result == 0) {
        result = coreMotion.motion->StartPos(&move);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(move.axis);
    }

    int stopResult = 0;
    for (unsigned int channel = 0; channel < channelCount; ++channel) {
        if (started[channel]) {
            const int channelResult = retryWhileSettingsApply(
                [&]() { return eventControl.StopPSO(channel); });
            if (stopResult == 0) {
                stopResult = channelResult;
            }
        }
    }

    return result != 0 ? result : stopResult;
}
// </TASK_MEMBERS>

void RunTask() {
    // <TASK_BODY>
    EventControl eventControl{&Wmx3Lib};
    CheckCoreMotion(RunCanonicalTask90(eventControl, Wmx3Lib_cm), "RunCanonicalTask90");
// </TASK_BODY>
    taskSucceeded = true;
}

bool EqualsIgnoreCase(std::string_view left, std::string_view right) {
    if (left.size() != right.size()) {
        return false;
    }
    for (std::size_t index = 0; index < left.size(); ++index) {
        const auto leftChar =
            static_cast<unsigned char>(left[index]);
        const auto rightChar =
            static_cast<unsigned char>(right[index]);
        if (std::tolower(leftChar) != std::tolower(rightChar)) {
            return false;
        }
    }
    return true;
}

class CleanupGuard {
public:
    CleanupGuard() = default;
    CleanupGuard(const CleanupGuard&) = delete;
    CleanupGuard& operator=(const CleanupGuard&) = delete;

    ~CleanupGuard() {
        Cleanup();
    }
};

}  // namespace

int main(int argc, char* argv[]) {
    std::cout << "Program begin.\n";

    if (argc > 1 && argv[1] != nullptr &&
        EqualsIgnoreCase(argv[1], "compile-only")) {
        std::cout
            << "Compilation validation succeeded; "
               "WMX3 execution was skipped.\n";
        return 0;
    }

    CleanupGuard cleanupGuard;
    try {
        ValidateTaskMetadata();
        InitializeWmx3();
        StartTaskLog(argc, argv);
        RunTask();
        if (!taskSucceeded) {
            throw std::runtime_error(
                "Task did not complete successfully.");
        }
        StopTaskLog();
        std::cout << "Program end.\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        StopTaskAxesNoThrow();
        return 1;
    } catch (...) {
        std::cerr << "Unknown error while running the WMX3 task.\n";
        StopTaskAxesNoThrow();
        return 1;
    }
}
