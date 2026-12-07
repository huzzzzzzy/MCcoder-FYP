# wmx3Api::AdvSync::StartECAM

Kind: method family
Owner: wmx3Api::AdvSync
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvSync::StartECAM
- StartECAM
- wmx3Api::AdvSync

## Signatures

```cpp
WMX3APIFUNC StartECAM(int slaveChannel);
```

```cpp
WMX3APIFUNC StartECAM(int channelCount, int slaveChannel[]);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 219 行，探针 `p0170`。
- `AdvancedMotionApi.h` 第 220 行，探针 `p0171`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

