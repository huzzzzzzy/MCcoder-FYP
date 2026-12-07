# wmx3Api::EventControl::StartPSO

Kind: method family
Owner: wmx3Api::EventControl
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::EventControl::StartPSO
- StartPSO
- wmx3Api::EventControl

## Signatures

```cpp
WMX3APIFUNC StartPSO(unsigned int channel);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `EventApi.h` 第 980 行，探针 `p0188`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_event_control.html#a6fe71146551ed24c92f656cce15e6a3c

Start a position synchronous output channel. A position synchronous output channel must be started before it controls the output.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant.

See also Position Synchronous Output (PSO)


## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
