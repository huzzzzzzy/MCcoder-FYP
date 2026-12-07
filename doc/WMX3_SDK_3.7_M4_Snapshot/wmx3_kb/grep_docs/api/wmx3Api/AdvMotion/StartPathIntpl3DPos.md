# wmx3Api::AdvMotion::StartPathIntpl3DPos

Kind: method family
Owner: wmx3Api::AdvMotion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartPathIntpl3DPos
- StartPathIntpl3DPos
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC StartPathIntpl3DPos(PathIntpl3DCommand *pPathIntplCommand, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartPathIntpl3DPos(PathIntpl3DCommand *pPathIntplCommand, TriggerEvents *pTriggerEvents);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `AdvancedMotionApi.h` 第 901 行，探针 `p0042`。
- `AdvancedMotionApi.h` 第 903 行，探针 `p0043`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 3



Source: classwmx3_api_1_1_adv_motion.html#a15ee05ff5041683286fdf2ea46c22282

Start an absolute position 3D path interpolation motion. This motion command combines line interpolation and circular interpolation in one path.

Parameters [in] pPathIntplCommand A pointer to a PathIntplCommand that contains the path interpolation parameters. All positions are specified as absolute positions. [in] numAddlCommands An optional argument that specifies the number of
additional commands to append after pPathIntplCommand . [in] pPathIntplAddlCommand An optional argument that is a pointer to an array of PathIntpl3DAdditionalCommand objects. The size of the array should be equal to numAddlCommands .

Remarks

This function allocates memory dynamically when called for the first time for the first interpolating axis (axis[0]) after starting the WMX3 engine. See CreatePathIntplBuffer for additional information. See Function Calls related Memory
Allocation for additional information regarding dynamically allocated memory.

The numAddlCommands and pPathIntplAddlCommand optional arguments can be specified to append additional segments to the path interpolation command after the segments defined in pPathIntplCommand . The pPathIntplAddlCommand argument is
specified as a pointer to an array, and any number of additional commands may be specified as long as the path interpolation memory buffer for the commanded axis (created with CreatePathIntplBuffer ) is large enough to hold all segments
that are defined in pPathIntplCommand and pPathIntplAddlCommand .

See also 3D Path Interpolation
