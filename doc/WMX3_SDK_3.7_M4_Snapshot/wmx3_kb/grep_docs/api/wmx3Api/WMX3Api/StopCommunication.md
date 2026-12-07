# wmx3Api::WMX3Api::StopCommunication

Kind: method family
Owner: wmx3Api::WMX3Api
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::WMX3Api::StopCommunication
- StopCommunication
- wmx3Api::WMX3Api

## Signatures

```cpp
WMX3APIFUNC StopCommunication(unsigned int waitTimeMilliseconds = 0);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `WMX3Api.h` 第 966 行，探针 `p0270`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_w_m_x3_api.html#a87dfd61c70f9161923b1ad48475ee2d7

Stop communication with the servo network.

Parameters waitTimeMilliseconds The amount of time to wait for communication to be stopped before returning. If this argument is set to 0, or it is not specified, this function will send a signal to stop communication but may return before
communication is completely stopped. If this argument is set to a nonzero value, the function will block and not return until communication is stopped or the waitTimeMilliseconds time elapses. In this case, an error will be returned if
waitTimeMilliseconds elapses before communication is stopped. If an error is returned this way, the signal to stop communication will remain set and communication may still become established a few moments later.

Remarks

This function can be called after establishing communication with the servo network using the StartCommunication function. This function will end communication with the servo network. To check if communication with the servo network has
been successfully stopped, call the GetStatus API function and check the Engine State variable. If the Engine State is no longer Communicating , communication has been stopped (the Engine State will normally be Running at this point).

Note that the Engine State will not immediately change to Running immediately after this function is called. Even after this function returns, it may be necessary to wait for several seconds before GetStatus returns the Running engine
status. If a value is specified for the waitTimeMilliseconds parameter, this function will wait until the engine status changes to Running or the specified time out period elapses before returning.

No function that requires communication with the servo network may be executed after communication is stopped. StartCommunication may be called again to reestablish communication with the servo network.
