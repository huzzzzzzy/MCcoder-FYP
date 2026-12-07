# wmx3Api::Config::SetHomeParam

Kind: method family
Owner: wmx3Api::Config
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Config::SetHomeParam
- SetHomeParam
- wmx3Api::Config

## Signatures

```cpp
WMX3APIFUNC SetHomeParam(int axis, HomeParam *pParam, HomeParam *pParamError = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 1910 行，探针 `p0194`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_config.html#a2f773a1f0ff21e54e7d7bd4edb8b44ad

Set home parameter settings for an axis.

Parameters [in] axis The axis to set the home parameters. [in] pParam A pointer to an object of the HomeParam class that contains the feedback parameters to apply. [out] pParamError An optional argument that returns which parameters were
invalid. Each value inside the HomeParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
