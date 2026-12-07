# Tutorial 1-4: Error handling

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: General Programming Guideline > Tutorial > Tutorial 1: Creating a C++ Project > Tutorial 1-4: Error handling
Scope: programming
Source: _w_m_x_d_o_c__t_u_t_o_r_i_a_l__s_e_c1_4.html

## Tutorial 1-4: Error handling

Until now, the example code did not check the function return values for errors. In an actual application, the return value of each function must be checked and any detected errors handled properly.

Each WMX3 function call returns an error code that can be converted to an error message string with the ErrorToString function. The None error code indicates success.

The following adds basic error checking to the example code. If an error occurs, processing is halted, communication is stopped, and the device is closed.

```cpp
using namespace wmx3Api;
WMX3Api wmxlib;
int err;
char errString[256];

printf("Starting application...\n");

err = wmxlib.CreateDevice(_T("C:\\Program Files\\SoftServo\\WMX3"), DeviceType::DeviceTypeNormal);
if (err != ErrorCode::None) {
    wmxlib.ErrorToString(err, errString, sizeof(errString));
    printf("Failed to create device. Error=%d (%s)\n", err, errString);
    goto exit;
}

err = wmxlib.StartCommunication(5000); //Wait up to 5 seconds for communication to start
if (err != ErrorCode::None) {
    wmxlib.ErrorToString(err, errString, sizeof(errString));
    printf("Failed to start communication. Error=%d (%s)\n", err, errString);
    goto exit;
}

Sleep(5000); //Wait five seconds before stopping communication

exit:

err = wmxlib.StopCommunication();
if (err != ErrorCode::None) {
    wmxlib.ErrorToString(err, errString, sizeof(errString));
    printf("Failed to stop communication. Error=%d (%s)\n", err, errString);
}

err = wmxlib.CloseDevice();
if (err != ErrorCode::None) {
    wmxlib.ErrorToString(err, errString, sizeof(errString));
    printf("Failed to close device. Error=%d (%s)\n", err, errString);
}

printf("Press any key to exit.\n");
getchar();
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
