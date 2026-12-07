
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
