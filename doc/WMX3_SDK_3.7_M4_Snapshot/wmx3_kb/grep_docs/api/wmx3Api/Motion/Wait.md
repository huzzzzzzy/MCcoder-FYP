# wmx3Api::Motion::Wait

Kind: method family
Owner: wmx3Api::Motion
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::Motion::Wait
- Wait
- wmx3Api::Motion

## Signatures

```cpp
WMX3APIFUNC Wait(int axis);
```

```cpp
WMX3APIFUNC Wait(AxisSelection *pAxisSelection);
```

```cpp
WMX3APIFUNC Wait(WaitCondition *pWaitCondition);
```

```cpp
WMX3APIFUNC Wait(int axis, unsigned int waitTimeMilliseconds);
```

```cpp
WMX3APIFUNC Wait(AxisSelection *pAxisSelection, unsigned int waitTimeMilliseconds);
```

```cpp
WMX3APIFUNC Wait(WaitCondition *pWaitCondition, unsigned int waitTimeMilliseconds);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `CoreMotionApi.h` 第 2778 行，探针 `p0007`。
- `CoreMotionApi.h` 第 2779 行，探针 `p0008`。
- `CoreMotionApi.h` 第 2780 行，探针 `p0009`。
- `CoreMotionApi.h` 第 2781 行，探针 `p0010`。
- `CoreMotionApi.h` 第 2782 行，探针 `p0011`。
- `CoreMotionApi.h` 第 2783 行，探针 `p0012`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明 1



Source: classwmx3_api_1_1_motion.html#a2575cb477eca122b4e45577c67f1693a

Start a blocking wait command, returning only when the axes become idle.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to wait for.

Remarks

This function will block execution and will return execution to the calling thread only when the specified axes enter the Idle operation state.

All specified axes must be Idle at the same time for this function to return execution to the calling thread. If one of the specified axes becomes Idle , but then receives a new position command before every other axis becomes Idle , this
function will not return execution until the new position command is finished.

If any specified axis goes offline, generates an amp alarm, triggers a limit switch, or changes to servo off state, this function will stop blocking and return the ServoOffline , AxisAmpAlarm , AxisSoftLimit , AxisNearLimit ,
AxisExternalLimit , AxisHardLimit , or ServoOff error code.

Each Device can only process one Wait function at one time. If multiple threads call the Wait function, the timings at which execution is returned to the calling threads is undefined. As explained in CreateDevice , each thread should create
its own device.


## 继承说明 2



Source: classwmx3_api_1_1_motion.html#ac7f541acb3d922382d4f84082d4e6a7d

Start a blocking wait command, returning only when the axes become idle.

Parameters [in] pAxisSelection A pointer to a AxisSelection class object that specifies the axes to wait for. [in] waitTimeMilliseconds The maximum amount of time to wait before returning. If the waitTimeMilliseconds elapses before the axes
become Idle , a WaitTimeout error will be returned. To specify no maximum wait time and wait indefinitely until the axes become idle, set this value to the constant INFINITE (0xFFFFFFFF).

Remarks

This function is similar to Wait , except it returns execution to the calling thread if the specified wait time elapses before the specified axis becomes Idle . If any of the specified axes is not Idle when this function returns, it will
return the WaitTimeout error.


## 继承说明 3



Source: classwmx3_api_1_1_motion.html#a0bc2b2c689510a31603bd5cd83274bfa

Start a blocking wait command, returning only when the specified wait condition becomes true.

Parameters [in] pWaitCondition A pointer to a WaitCondition that describes the wait condition.

Remarks

This function will block execution and will return execution to the calling thread only when the specified wait condition becomes true. See WaitCondition for information regarding the available wait conditions.

If the specified WaitConditionType is AxisIdle , MotionStarted , or MotionStartedOverrideReady , this function will monitor the specified axes for errors. If any specified axis goes offline, generates an amp alarm, triggers a limit switch,
or changes to servo off state, this function will stop blocking and return the ServoOffline , AxisAmpAlarm , AxisSoftLimit , AxisNearLimit , AxisExternalLimit , AxisHardLimit , or ServoOff error code.

Each Device can only process one Wait function at one time. If multiple threads call the Wait function, the timings at which execution is returned to the calling threads is undefined. As explained in CreateDevice , each thread should create
its own device.


## 继承说明 4



Source: classwmx3_api_1_1_motion.html#a808dd445ee4e2d31b47538161b2c786e

Start a blocking wait command, returning only when the specified wait condition becomes true.

Parameters [in] pWaitCondition A pointer to a WaitCondition that describes the wait condition. [in] waitTimeMilliseconds The maximum amount of time to wait before returning. If the waitTimeMilliseconds elapses before the axes become Idle ,
a WaitTimeout error will be returned. To specify no maximum wait time and wait indefinitely until the axes become idle, set this value to the constant INFINITE (0xFFFFFFFF).

Remarks

This function is similar to Wait , except it returns execution to the calling thread if the specified wait time elapses before the specified wait condition becomes true. If the specified wait condition is not true when this function
returns, it will return the WaitTimeout error.


## 继承说明 5



Source: classwmx3_api_1_1_motion.html#a7f6670155c871d765af1a345c4ae201c

Start a blocking wait command, returning only when the axis becomes idle.

Parameters [in] axis The axis to wait for.

Remarks

This function will block execution and will return execution to the calling thread only when the specified axis enters the Idle operation state.

If the specified axis goes offline, generates an amp alarm, triggers a limit switch, or changes to servo off state, this function will stop blocking and return the ServoOffline , AxisAmpAlarm , AxisSoftLimit , AxisNearLimit ,
AxisExternalLimit , AxisHardLimit , or ServoOff error code.

Each Device can only process one Wait function at one time. If multiple threads call the Wait function, the timings at which execution is returned to the calling threads is undefined. As explained in CreateDevice , each thread should create
its own device.


## 继承说明 6



Source: classwmx3_api_1_1_motion.html#a10dae99e109a2212386362fe5eb8a5b5

Start a blocking wait command, returning only when the axis becomes idle or the wait time elapses.

Parameters [in] axis The axis to wait for. [in] waitTimeMilliseconds The maximum amount of time to wait before returning. If the waitTimeMilliseconds elapses before the axis becomes Idle , a WaitTimeout error will be returned. To specify no
maximum wait time and wait indefinitely until the axis becomes idle, set this value to the constant INFINITE (0xFFFFFFFF).

Remarks

This function is similar to Wait , except it returns execution to the calling thread if the specified wait time elapses before the specified axis becomes Idle . If the specified axis is not Idle when this function returns, it will return
the WaitTimeout error.


## SDK 3.7 项目用法

- [path](../../../guide/sdk37-compat/path.md)
- [trigger](../../../guide/sdk37-compat/trigger.md)
