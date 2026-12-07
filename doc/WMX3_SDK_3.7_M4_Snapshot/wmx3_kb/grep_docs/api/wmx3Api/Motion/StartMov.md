# wmx3Api::Motion::StartMov

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::StartMov
- StartMov
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC StartMov(PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartMov(unsigned int numCommands, PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2720 行，探针 `p0103`。
- `CoreMotionApi.h` 第 2723 行，探针 `p0104`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_motion.html#a5811733ce4f6706bf9302e1b21876e81

Start a relative position command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion.

Remarks

This function moves the specified axis to the specified relative position using a motion profile that is calculated by the specified parameters. The target position is relative to the command position of the axis at the time that this
function is executed. If this function overrides another position command, the target position will be relative to the target position of the position command that is overridden.

See also Tutorial 3: Basic Motion Functions


## 继承说明 2



Source: classwmx3_api_1_1_motion.html#a074529bb0274072d87c8e736d7d78f27

Start a relative triggered position command with multiple trigger events.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function moves the specified axis to the specified relative position using a motion profile that is calculated by the specified parameters. The target position is relative to the command position of the axis at the time that this
function is executed. If this function overrides another position command, the target position will be relative to the target position of the position command that is overridden. The motion will only begin when the specified multiple-event
trigger condition is satisfied.

See also Tutorial 3: Basic Motion Functions , Trigger Events


## 继承说明 4



Source: classwmx3_api_1_1_motion.html#a4adce35fe530994ecd0eeb2b7fdc1d11

Start relative position commands for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands.

Remarks

This function executes the StartMov function for multiple axes.


## 继承说明 5



Source: classwmx3_api_1_1_motion.html#a0d1cb5010e96afe341fc778f5edbc87d

Start relative triggered position commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. All commanded axes share the same trigger events. This parameter should not be an
array.

Remarks

This function executes the StartMov function for multiple axes.



## SDK 3.7 项目用法

- [trigger](../../../guide/sdk37-compat/trigger.md)
