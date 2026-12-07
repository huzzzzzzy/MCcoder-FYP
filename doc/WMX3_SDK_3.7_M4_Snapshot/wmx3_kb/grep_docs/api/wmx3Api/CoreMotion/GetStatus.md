# wmx3Api::CoreMotion::GetStatus

Kind: method family
Owner: wmx3Api::CoreMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::CoreMotion::GetStatus
- GetStatus
- wmx3Api::CoreMotion

## Signatures

```cpp
WMX3APIFUNC GetStatus(CoreMotionStatus* status);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 3045 行，探针 `p0036`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_core_motion.html#afd1be408f4bcfb5c8e44a5dbbecf8b9d

Read the current system status from the engine.

Parameters [out] status A pointer to an object of the CoreMotionStatus class that will be filled in with the current system status.

Remarks

This function obtains the main status of the entire system and all axes. This function is typically called at regular intervals using a timer loop in order to monitor the status of the system and update the user interface.

This function has a comparatively low execution overhead, as the statuses are read directly from memory without communicating with the engine.

See also Status - Overview
