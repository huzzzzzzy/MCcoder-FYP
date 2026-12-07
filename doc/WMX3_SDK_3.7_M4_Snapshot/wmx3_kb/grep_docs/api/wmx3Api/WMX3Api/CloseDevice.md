# wmx3Api::WMX3Api::CloseDevice

Kind: method family
Owner: wmx3Api::WMX3Api
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::WMX3Api::CloseDevice
- CloseDevice
- wmx3Api::WMX3Api

## Signatures

```cpp
WMX3APIFUNC CloseDevice(bool exitNoDev = true);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `WMX3Api.h` 第 947 行，探针 `p0258`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_w_m_x3_api.html#a8981447f9e6d6cff79ca79bede6e647b

Close a device.

Parameters [in] exitNoDev If set to true, the engine will exit if the closed device is the last open device (excluding DeviceTypeExitWOCnt devices). If set to false, the engine will not exit even if the closed device is the last open
device. This parameter will be set to true if not specified.

Remarks

This function closes the device used to interface with the WMX3 engine that has been created with the CreateDevice function. Each object of the WMX3Api class that has successfully created a device must call the CloseDevice function before
the user application exits or the object is deleted.

The WMX3 engine automatically exits when all devices have been closed with this function. If any devices are not closed when the user application exits, the WMX3 engine will remain running. (The engine will close if the Watchdog timer runs
out.)

This function is blocking. When this function is called, execution will return to the calling thread only after the device is closed, or when the time out period elapses.

See also Devices
