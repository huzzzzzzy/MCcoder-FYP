# Self Devices

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: General Programming Guideline > Architecture > Devices > Self Devices
Scope: programming
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__d_e_v_i_c_e__s_e_l_f__d_e_v_i_c_e.html

## Self Devices

Module classes containing the API functions use the device created by the WMX3Api object that is passed to the constructors of these classes. These classes can also be instantiated using the default constructor with no arguments. In this
case, the class is instantiated with a self device.

The module classes of the standard modules are as follows.

Module | Class
CoreMotion | CoreMotion
Log | Log
ApiBuffer | ApiBuffer
CyclicBuffer | CyclicBuffer
Compensation | Compensation
IO | IO
Event | EventControl
AdvancedMotion | AdvancedMotion
UserMemory | UserMemory
PMMotion | PMMotion

A self device is a device that is created in the constructor of a module class. The self device is not associated with a WMX3Api object instantiated by the user. The self device cannot be accessed directly, but allows the module class to
call API functions without passing in a WMX3Api object to the constructor.

The self device is closed in the destructor of the module class.

A self device cannot be created if the engine is not running when the constructor is called. The engine must first be started by creating a normal device elsewhere or calling the StartEngine function. (The StartEngine function can be called
without creating a device.)

To determine if a self device has been successfully created, call the IsDeviceValid function of the module class (the previous link links to the function of the CoreMotion module class) after the constructor is called. If this function
returns TRUE, a self device has been successfully created.

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
