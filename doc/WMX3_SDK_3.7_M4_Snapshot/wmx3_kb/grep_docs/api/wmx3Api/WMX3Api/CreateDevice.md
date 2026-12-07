# wmx3Api::WMX3Api::CreateDevice

Kind: method family
Owner: wmx3Api::WMX3Api
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::WMX3Api::CreateDevice
- CreateDevice
- wmx3Api::WMX3Api

## Signatures

```cpp
WMX3APIFUNC CreateDevice(const char* path, DeviceType::T type = DeviceType::T::DeviceTypeNormal, unsigned int waitTimeMilliseconds = 0, int core = -1, long long affinityMask = 0);
```

```cpp
WMX3APIFUNC CreateDevice(const wchar_t* path, DeviceType::T type = DeviceType::T::DeviceTypeNormal, unsigned int waitTimeMilliseconds = 0, int core = -1, long long affinityMask = 0);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `WMX3Api.h` 第 945 行，探针 `p0261`。
- `WMX3Api.h` 第 946 行，探针 `p0262`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_w_m_x3_api.html#acdf68c4d0df80ffe358ab80410053301

Create a device to interface with the WMX3 engine.

Parameters [in] path The full path of the directory that contains the WMX3 engine (WMX3Engine.rtss). [in] type An optional argument that specifies the type of device to create. This determines the method by which the device executes API
functions. Also see Device Types . [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait after the device is created to verify that the engine is in a normal state. If no value is specified or 0 is
specified, this function will not verify whether the engine is a normal state. If a value greater than 0 is specified, this function will continue to block after the device is created to communicate with the engine and verify that the
engine is in a normal state. This function returns when the engine is confirmed to be in a normal state or when the specified time elapses. If this function cannot verify that the engine is in a normal state after waiting for the specified
time, it will return the SystemInitializationNotDone error. [in] core An optional argument that sets the CPU core to run the engine on. The specified core must be assigned to the RTX operating system. If the specified core does not exist or
is not assigned to the RTX operating system, the default core will be used instead. This argument will have no effect if the engine is already running when this function is called. [in] affinityMask An optional argument that can be used to
specify more than one CPU core to run the engine on. For example, to run the engine on CPU cores 0, 1, and 2, the affinity mask should be set to (1 << 0) | (1 << 1) | (1 << 2). The specified cores must be assigned to the RTX operating
system. If both "core" and "affinityMask" are specified, the engine will run on all cores specified in either of these values. This argument will have no effect if the engine is already running when this function is called.

Remarks

Each WMX3Api object must call this function first to establish an interface with the WMX3 engine before calling any API function (with a few exceptions). After this function succeeds and returns None , other API functions can be called.

A pointer to a WMX3Api object must be passed to the constructor of classes that contain the API functions of each module. Before calling any API functions contained in that class, the CreateDevice function must be called from the passed
WMX3Api object. The CreateDevice function can be called before or after passing the WMX3Api object to the constructor.

If this function is not called, or if this function fails, all other API functions (with a few exceptions) will return the DeviceIsNull error.

Once a device is succesfully created for a WMX3Api object, it will not need to call this function again unless the device is closed with the CloseDevice function).

Each thread in the user application must instantiate a separate WMX3Api object and call CreateDevice . If multiple threads call API functions using the same device, there may be a delay when calling API functions, and some API functions
such as Wait will not operate correctly due to shared resources.

If the WMX3 engine process is not running when this function is called, the WMX3 engine process will be started.

Up to maxDevices devices may exist at the same time, and may independently communicate with the WMX3 engine. Therefore, the user application may call WMX3 library API functions from up to maxDevices threads. Attempting to create more than
maxDevices devices will cause this API function to return the ReachMaxChannelNumber error.

This function is blocking, and may take several seconds or more before it returns a value.

See also Devices


## 继承说明 2



Source: classwmx3_api_1_1_w_m_x3_api.html#a8bb58cd0e4a5df43772bedd194d5b0b7

Create a device to interface with the WMX3 engine.

Parameters [in] path The full path of the directory that contains the WMX3 engine (WMX3Engine.rtss). [in] type An optional argument that specifies the type of device to create. This determines the method by which the device executes API
functions. [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait after the device is created to verify that the engine is in a normal state. If no value is specified or 0 is specified, this function will
not verify whether the engine is a normal state. If a value greater than 0 is specified, this function will continue to block after the device is created to communicate with the engine and verify that the engine is in a normal state. This
function returns when the engine is confirmed to be in a normal state or when the specified time elapses. If this function cannot verify that the engine is in a normal state after waiting for the specified time, it will return the
SystemInitializationNotDone error. [in] core An optional argument that sets the CPU core to run the engine on. The specified core must be assigned to the RTX operating system. If the specified core does not exist or is not assigned to the
RTX operating system, the default core will be used instead. This argument will have no effect if the engine is already running when this function is called. [in] affinityMask An optional argument that can be used to specify more than one
CPU core to run the engine on. For example, to run the engine on CPU cores 0, 1, and 2, the affinity mask should be set to (1 << 0) | (1 << 1) | (1 << 2). The specified cores must be assigned to the RTX operating system. If both "core" and
"affinityMask" are specified, the engine will run on all cores specified in either of these values. This argument will have no effect if the engine is already running when this function is called.

Remarks

This function is a variation of CreateDevice that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.

See also Devices
