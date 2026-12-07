# Tutorial 5-2: Executing the application

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: General Programming Guideline > Tutorial > Tutorial 5: Creating a Python Script File > Tutorial 5-2: Executing the application
Manual version: 3.6u1
Source: _w_m_x_d_o_c__t_u_t_o_r_i_a_l__s_e_c5_2.html

The WMX3Api class contains functions that are central to the operation of the WMX3 library, but most WMX3 functions are organized into modules. Each module has a class that the functions in the module can be called from.

When instantiating a class object of one of these modules, a WMX3Api object must be passed to the constructor. The WMX3Api that is passed to the constructor must have successfully called the CreateDevice function before the class object of
the module can call any functions (attempting to call functions before that will result in an error being returned). The WMX3Api object can call CreateDevice before or after it is passed to the constructor. After the WMX3Api object calls
the CloseDevice function, the class object that the WMX3Api object was passed to will no longer be able to execute functions.

Many motion functions are organized into the CoreMotion module. Functions from this module can be called from the CoreMotion class.

The servo of an axis must be turned on before it can execute any motion commands. The SetServoOn function in the CoreMotion module can be called to turn an axis servo on or off. The servo must be turned off before communication can be
stopped.

The following adds an instance of the CoreMotion class to the example code, and calls the SetServoOn function.

```
from WMX3ApiPython import *
from time import *

def main():

    print('starting application...')

    wmxlib = WMX3Api()
    wmxlib_cm = CoreMotion(wmxlib)
    err = 0

    err = wmxlib.CreateDevice('C:\\Program Files\\SoftServo\\WMX3\\', DeviceType.DeviceTypeNormal)
    if err != ErrorCode.PyNone:
        print('Failed CreateDevice %08x %s' % (err, WMX3Api.ErrorToString(err)))
        return 1

    err = wmxlib.StartCommunication(5000)  #Wait for up to 5 seconds for communication to start
    if err != ErrorCode.PyNone:
        print('Failed StartCommunication %08x %s' % (err, WMX3Api.ErrorToString(err)))
        wmxlib.CloseDevice()
        return 1

    err = wmxlib_cm.axisControl.SetServoOn(0, 1) #Set axis 0 servo on
    if err != ErrorCode.PyNone:
        print('Failed to set servo on %08x %s' % (err, CoreMotion.ErrorToString(err)))
        wmxlib.StopCommunication()
        wmxlib.CloseDevice()
        return 1

    sleep(5) #Wait five seconds before stopping communication

    err = wmxlib_cm.axisControl.SetServoOn(0, 0) #Set axis 0 servo off
    if err != ErrorCode.PyNone:
        print('Failed to set servo off %08x %s' % (err, CoreMotion.ErrorToString(err)))
        wmxlib.StopCommunication()
        wmxlib.CloseDevice()
        return 1

    ret = wmxlib.StopCommunication()
    if err != ErrorCode.PyNone:
        print('Failed StopCommunication %08x %s' % (err, WMX3Api.ErrorToString(err)))
        wmxlib.CloseDevice()
        return 1

    ret = wmxlib.CloseDevice()
    if err != ErrorCode.PyNone:
        print('Failed StopCommunication %08x %s' % (err, WMX3Api.ErrorToString(err)))
        wmxlib.CloseDevice()
        return 1

    print('Press any key to exit.')
    input()

    return 0

if __name__ == '__main__':
    main()
```
