# Tutorial 1-6: Calling a function from another module

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: General Programming Guideline > Tutorial > Tutorial 1: Creating a C++ Project > Tutorial 1-6: Calling a function from another module
Scope: programming
Source: _w_m_x_d_o_c__t_u_t_o_r_i_a_l__s_e_c1_6.html

## Tutorial 1-6: Calling a function from another module

The WMX3Api class contains functions that are central to the operation of the WMX3 library, but most WMX3 functions are organized into modules. Each module has a class that the functions in the module can be called from.

When instantiating a class object of one of these modules, a WMX3Api object must be passed to the constructor. The WMX3Api that is passed to the constructor must have successfully called the CreateDevice function before the class object of
the module can call any functions (attempting to call functions before that will result in an error being returned). The WMX3Api object can call CreateDevice before or after it is passed to the constructor. After the WMX3Api object calls
the CloseDevice function, the class object that the WMX3Api object was passed to will no longer be able to execute functions.

Many motion functions are organized into the CoreMotion module. Functions from this module can be called from the CoreMotion class.

The servo of an axis must be turned on before it can execute any motion commands. The SetServoOn function in the CoreMotion module can be called to turn an axis servo on or off. The servo must be turned off before communication can be
stopped.

The following adds an instance of the CoreMotion class to the example code, and calls the SetServoOn function.

```cpp
using namespace wmx3Api;
WMX3Api wmxlib;
CoreMotion wmxlib_cm(&wmxlib);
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

err = wmxlib_cm.axisControl->SetServoOn(0, 1); //Set axis 0 servo on
if (err != ErrorCode::None) {
    wmxlib_cm.ErrorToString(err, errString, sizeof(errString));
    printf("Failed to set servo on. Error=%d (%s)\n", err, errString);
    goto exit;
}

Sleep(5000); //Wait five seconds before stopping communication

err = wmxlib_cm.axisControl->SetServoOn(0, 0); //Set axis 0 servo off
if (err != ErrorCode::None) {
    wmxlib_cm.ErrorToString(err, errString, sizeof(errString));
    printf("Failed to set servo off. Error=%d (%s)\n", err, errString);
    goto exit;
}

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
