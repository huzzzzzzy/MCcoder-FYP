# wmx3Api::Motion::StartPos

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::StartPos
- StartPos
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC StartPos(PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);
```

```cpp
WMX3APIFUNC StartPos(unsigned int numCommands, PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2719 行，探针 `p0019`。
- `CoreMotionApi.h` 第 2722 行，探针 `p0020`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_motion.html#a77568fe64b1c464554481daad716c2d9

Start an absolute position command.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion command.

Remarks

This function moves the specified axis to the specified absolute position using a motion profile that is calculated by the specified parameters.

See also Tutorial 3: Basic Motion Functions


## 继承说明 2



Source: classwmx3_api_1_1_motion.html#a87ece1a1eff737fde93b9104c97ca460

Start an absolute triggered position command with multiple trigger events.

Parameters [in] pPosCommand A pointer to an object of the PosCommand class that contains the parameters of the motion command. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function moves the specified axis to the specified absolute position using a motion profile that is calculated by the specified parameters. The motion will only begin when the specified multiple-event trigger condition is satisfied.

See also Tutorial 3: Basic Motion Functions , Trigger Events


## 继承说明 4



Source: classwmx3_api_1_1_motion.html#a896b6facad5ebb6306a67261ebc0e6c1

Start absolute position commands for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands.

Remarks

This function executes the StartPos function for multiple axes.


## 继承说明 5



Source: classwmx3_api_1_1_motion.html#a81b8dae07b37ce7f3e3d32cd6e37c966

Start absolute triggered position commands with multiple trigger events for multiple axes.

Parameters [in] numCommands The number of position commands. Each command controls a single axis. [in] pPosCommand A pointer to an array of objects of the PosCommand class that contain the parameters of the motion commands. The number of
objects in the array must be equal to numCommands. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. All commanded axes share the same trigger events. This parameter should not be an
array.

Remarks

This function executes the StartPos function for multiple axes.



## SDK 3.7 项目用法

- [trigger](../../../guide/sdk37-compat/trigger.md)
