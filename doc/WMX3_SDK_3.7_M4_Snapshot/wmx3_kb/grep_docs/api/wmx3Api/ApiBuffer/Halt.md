# wmx3Api::ApiBuffer::Halt

Kind: method family
Owner: wmx3Api::ApiBuffer
Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: compile_checked_signatures
Base manual: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::Halt
- Halt
- wmx3Api::ApiBuffer

## Signatures

```cpp
WMX3APIFUNC Halt(unsigned int channel);
```

```cpp
WMX3APIFUNC Halt(ApiBufferChannelSelection *pChannelSelection);
```

## 编译核验

声明来自当前安装 SDK 的头文件，对应调用形式已通过 MSVC C++17 检查。
默认参数取自头文件，编译记录验证显式传参的可调用性。其余语义说明沿用基底资料。

- `ApiBufferApi.h` 第 353 行，探针 `p0082`。
- `ApiBufferApi.h` 第 354 行，探针 `p0083`。

[迁移汇总](../../../guide/sdk37-compat/compiler_audit.md)

## 继承说明



Source: classwmx3_api_1_1_api_buffer.html#aa72903ceeafab70c16756fea25ddb52f

Halt an API buffer.

Parameters [in] channel The API buffer channel to halt.

Remarks

Stops the execution of an API buffer. This function will stop the API buffer from further calling API functions from the buffer, but it will not stop the effects of APIs that have already been executed. For example, if this function is
called after a motion API is executed from the API buffer, the motion will run to completion and will not stop.

After stopping an API buffer using this function, execution can be resumed from the next API function in the API buffer by calling the Execute API function again.

This function will block until the API buffer channel stops (typically for 1ms). At the time that this function returns without any errors, any other function in this class can be called assuming that the API buffer channel has stopped
executing APIs.

If this function is called for an API buffer that is executing the Motion::Wait function, the API buffer will be stopped after the wait completes. For more information, see Halting Execution .


## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
