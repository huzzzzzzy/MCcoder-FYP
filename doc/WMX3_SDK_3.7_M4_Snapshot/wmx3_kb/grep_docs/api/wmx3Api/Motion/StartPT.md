# wmx3Api::Motion::StartPT

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::StartPT
- StartPT
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC StartPT(PTCommand* pPTCommand, unsigned int numAddlCommands = 0, PTAdditionalCommand* pPTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartPT(PTCommand* pPTCommand, TriggerEvents* pTriggerEvents);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2839 行，探针 `p0220`。
- `CoreMotionApi.h` 第 2844 行，探针 `p0221`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 3



Source: classwmx3_api_1_1_motion.html#aebe56252d025ae2973e305c27e109a72

Start executing a PT motion command.

Parameters [in] pPTCommand A pointer to a PTCommand that contains the PT parameters. [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPVTCommand . [in] pPTAddlCommand An optional
argument that is a pointer to an array of PTAdditionalCommand objects. The size of the array should be equal to numAddlCommands .

Remarks

A PT motion command consists of a sequence of position-time points. The axis will travel through each point position at the specified time. The velocity between two points is constant, but may not be continuous at the interface of each
point.

The PT command will start with the initial position equal to the current command position of the axis, the initial velocity equal to 0, and the initial time equal to 0. This initial point does not need to be specified (if the first point of
PTCommand has a timeMilliseconds of 0, that point is ignored).

The point times must be specified in ascending order. The point times do not need to be a multiple of the cycle time. The minimum number of points is 1 (with a time greater than 0).

This function will construct a rudimentary profile consisting of sequences of constant-velocity segments. The acceleration when switching from one velocity to another is infinite.

This function allocates memory dynamically when called for the first time for the commanded axis after starting the WMX3 engine. See CreatePVTBuffer for additional information. See Function Calls related Memory Allocation for additional
information regarding dynamically allocated memory.

The numAddlCommands and pPTAddlCommand optional arguments can be specified to append additional points to the PT command after the points defined in pPTCommand . The pPTAddlCommand argument is specified as a pointer to an array, and any
number of additional commands may be specified as long as the PVT memory buffer for the commanded axis (created with CreatePVTBuffer ) is large enough to hold all points that are defined in pPTCommand and pPTAddlCommand .

See also PVT Command
