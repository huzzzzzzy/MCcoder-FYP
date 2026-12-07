# wmx3Api::WMX3Api::StartCommunication

Kind: method family
Owner: wmx3Api::WMX3Api
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::WMX3Api::StartCommunication
- StartCommunication
- wmx3Api::WMX3Api

## Signatures

```cpp
WMX3APIFUNC StartCommunication(unsigned int waitTimeMilliseconds = 0);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `WMX3Api.h` 第 965 行，探针 `p0268`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_w_m_x3_api.html#a5c6aac8b393e06eee2c3627bd171f43e

Start communication with the servo network.

Parameters waitTimeMilliseconds The amount of time to wait for communication to be established before returning. If this argument is set to 0, or it is not specified, this function will send a signal to start communication but may return
before communication is completely established. If this argument is set to a nonzero value, the function will block and not return until communication is established or the waitTimeMilliseconds time elapses. In this case, an error will be
returned if waitTimeMilliseconds elapses before communication is established. If an error is returned this way, the signal to start communication will remain set and communication may still become established a few moments later.

Remarks

This function must be called before performing any other functions that require communication with the servo network.

To check if communication with the servo network can be started, call the GetStatus API function and check the Engine State variable. If this value is equal to Idle , communication cannot be started yet and calling this function will have
no effect. If this value is equal to Running , communication can be started with this function.

Even if Engine State is equal to Running , some additional time is required to establish a link with the network. Calling this function at this time will cause it to return the StartCommunicationError . If this occurs, call this function
after waiting for a few seconds.

To check if communication with the servo network has been successfully established, again call the GetStatus API function and check the Engine State variable. If Engine State is equal to Communicating , communication is working.

This function is blocking. When this function is called, execution will return only when a network communication request is initiated, or when the initiation of the network communication request times out. Note that the engine status will
not immediately change to Communicating after the network communication request is initiated. Even after this function returns, it may be necessary to wait for several seconds before GetStatus returns the Communicating status. If a value is
specified for the waitTimeMilliseconds parameter, this function will wait until the engine status changes to Communicating or the specified time out period elapses before returning.

Functions that require communication with the servo network will return errors unless they are executed after the Engine State becomes Communicating .
