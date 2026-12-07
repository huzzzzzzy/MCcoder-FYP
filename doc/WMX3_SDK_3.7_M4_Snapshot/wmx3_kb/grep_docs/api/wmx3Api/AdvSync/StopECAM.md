# wmx3Api::AdvSync::StopECAM

Kind: method family
Owner: wmx3Api::AdvSync
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvSync::StopECAM
- StopECAM
- wmx3Api::AdvSync

## Signatures

```cpp
WMX3APIFUNC StopECAM(int slaveChannel);
```

```cpp
WMX3APIFUNC StopECAM(int channelCount, int slaveChannel[]);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 221 行，探针 `p0173`。
- `AdvancedMotionApi.h` 第 222 行，探针 `p0174`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_adv_sync.html#af6e568354e5f45240d021225afb80e7b

Stop E-CAM control.

Parameters [in] channel The channel of E-CAM control. Each channel corresponds to a single slave axis. Up to maxEcamChannel channels may be operated at any time.

Remarks

This function stops E-CAM control for a channel. The E-CAM channel is specified, and not the slave axis number. If the E-CAM channel is not enabled and controlling an axis, an error will be returned.

This function is used to stop E-CAM control that was started with either the StartECAM API function.
