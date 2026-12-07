# wmx3Api::WMX3Api::SetDeviceName

Kind: method family
Owner: wmx3Api::WMX3Api
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::WMX3Api::SetDeviceName
- SetDeviceName
- wmx3Api::WMX3Api

## Signatures

```cpp
WMX3APIFUNC SetDeviceName(const char* name);
```

```cpp
WMX3APIFUNC SetDeviceName(const wchar_t* name);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `WMX3Api.h` 第 974 行，探针 `p0265`。
- `WMX3Api.h` 第 975 行，探针 `p0266`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_w_m_x3_api.html#ab0eb3de2e3e21658ec37be17e2e0392a

Set the name of this device.

Parameters [in] name A char array that contains the name of the device as a null-terminated string. The array must not be longer than maxDeviceName characters, or else the name will be truncated.

Remarks

This function sets the name of the device calling this function. The device name has no effect on the operation of the device, except that it makes the device easier to identify when using functions such as GetAllDevices .


## 继承说明 2



Source: classwmx3_api_1_1_w_m_x3_api.html#a8cc94969f3542fa99cac1daf4c59ebf4

Set the name of this device.

Parameters [in] name A wchar_t array that contains the name of the device as a null-terminated string. The array must not be longer than maxDeviceName characters, or else the name will be truncated.

Remarks

This function is a variation of SetDeviceName that sets the device name as a wchar_t string instead of a char string. Use this function when using Unicode character sets.
