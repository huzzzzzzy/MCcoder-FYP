# wmx3Api::Motion::StartPVT

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::StartPVT
- StartPVT
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC StartPVT(PVTCommand* pPVTCommand, unsigned int numAddlCommands = 0, PVTAdditionalCommand* pPVTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartPVT(PVTIntplCommand* pPVTCommand, unsigned int numAddlCommands = 0, PVTIntplAdditionalCommand* pPVTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartPVT(PVTCommand* pPVTCommand, TriggerEvents* pTriggerEvents);
```

```cpp
WMX3APIFUNC StartPVT(PVTIntplCommand* pPVTCommand, TriggerEvents* pTriggerEvents);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2837 行，探针 `p0142`。
- `CoreMotionApi.h` 第 2838 行，探针 `p0143`。
- `CoreMotionApi.h` 第 2842 行，探针 `p0144`。
- `CoreMotionApi.h` 第 2843 行，探针 `p0145`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 3



Source: classwmx3_api_1_1_motion.html#a6148c6ca4f03bc091a7cca99d5eadd29

Start executing a PVT motion command.

Parameters [in] pPVTCommand A pointer to a PVTCommand that contains the PVT parameters. [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPVTCommand . [in] pPVTAddlCommand An
optional argument that is a pointer to an array of PVTAdditionalCommand objects. The size of the array should be equal to numAddlCommands .

Remarks

A PVT motion command consists of a sequence of position-velocity-time points. The axis will travel through each point position at the specified time and velocity. The acceleration is linear between two points, but may not be continuous at
the interface of each point.

The PVT command will start with the initial position equal to the current command position of the axis, the initial velocity equal to 0, and the initial time equal to 0. This initial point does not need to be specified (if the first point
of PVTCommand has a timeMilliseconds of 0, that point is ignored).

The point times must be specified in ascending order. The point times do not need to be a multiple of the cycle time. The velocity is signed, and can accept positive and negative values. The minimum number of points is 1 (with a time
greater than 0).

This function allocates memory dynamically when called for the first time for the commanded axis after starting the WMX3 engine. See CreatePVTBuffer for additional information. See Function Calls related Memory Allocation for additional
information regarding dynamically allocated memory.

The numAddlCommands and pPVTAddlCommand optional arguments can be specified to append additional points to the PVT command after the points defined in pPVTCommand . The pPVTAddlCommand argument is specified as a pointer to an array, and any
number of additional commands may be specified as long as the PVT memory buffer for the commanded axis (created with CreatePVTBuffer ) is large enough to hold all points that are defined in pPVTCommand and pPVTAddlCommand .

See also PVT Command


## 继承说明 6



Source: classwmx3_api_1_1_motion.html#a664e2950973153ae727ec1c0b813c04e

Start executing a PVT interpolation motion command.

Parameters [in] pPVTCommand A pointer to a PVTIntplCommand that contains the PVT parameters. [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPVTCommand . [in] pPVTAddlCommand An
optional argument that is a pointer to an array of PVTIntplAdditionalCommand objects. The size of the array should be equal to numAddlCommands .

Remarks

This function is a variation of StartPVT that can command up to maxPvtInterpolateAxes axes at once. The commanded axes will all start motion during the same communication cycle, allowing coordination between the axes with the careful
selection of points.

This function allocates memory dynamically when called for the first time for each of the commanded axes after starting the WMX3 engine. See CreatePVTBuffer for additional information. See Function Calls related Memory Allocation for
additional information regarding dynamically allocated memory.

The numAddlCommands and pPVTAddlCommand optional arguments can be specified to append additional points to the PVT interpolation command after the points defined in pPVTCommand . The pPVTAddlCommand argument is specified as a pointer to an
array, and any number of additional commands may be specified as long as the PVT memory buffer for each commanded axis (created with CreatePVTBuffer ) is large enough to hold all points that are defined for that axis in pPVTCommand and
pPVTAddlCommand .

See also PVT Command
