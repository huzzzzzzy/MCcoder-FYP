# wmx3Api::Config::GetHomeParam

Kind: method family
Owner: wmx3Api::Config
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Config::GetHomeParam
- GetHomeParam
- wmx3Api::Config

## Signatures

```cpp
WMX3APIFUNC GetHomeParam(int axis, HomeParam *pParam);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 1922 行，探针 `p0192`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_config.html#a183f4e52b75b70b57dc7b370c7a7fef4

Get home parameter settings for an axis.

Parameters [in] axis The axis to get the home parameters [out] pParam A pointer to an object of the HomeParam class that will contain the current home parameters of the axis.

See also Parameters - Overview
