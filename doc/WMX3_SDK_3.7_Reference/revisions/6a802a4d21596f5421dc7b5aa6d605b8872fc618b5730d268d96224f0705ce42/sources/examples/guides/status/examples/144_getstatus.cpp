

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

