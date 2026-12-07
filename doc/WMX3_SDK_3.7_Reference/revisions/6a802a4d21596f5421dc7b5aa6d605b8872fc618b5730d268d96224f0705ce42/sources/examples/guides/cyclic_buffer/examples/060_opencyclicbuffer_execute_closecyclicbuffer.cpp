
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
