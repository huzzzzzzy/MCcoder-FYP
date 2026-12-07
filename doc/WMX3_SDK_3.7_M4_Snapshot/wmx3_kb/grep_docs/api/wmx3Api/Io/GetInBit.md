# wmx3Api::IO::GetInBit

Kind: method family
Owner: wmx3Api::IO
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::IO::GetInBit
- GetInBit
- wmx3Api::IO

## Signatures

```cpp
WMX3APIFUNC GetInBit(int addr, int bit, unsigned char *pData);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `IOApi.h` 第 263 行，探针 `p0216`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_io.html#a1f25f43fd86dd5056da621762aa08143

Get the value of an input bit.

Parameters [in] addr The byte address of the bit to get. [in] bit The bit address of the bit to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

It is recommended to use GetInBitEx for faster response.


## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
