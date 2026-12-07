# wmx3Api::ApiBuffer::SetWatch

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::SetWatch
- SetWatch
- WMX3APIFUNC SetWatch(unsigned int channel, ApiBufferWatch *pWatch);
- wmx3Api::ApiBuffer
- ApiBuffer

## Signatures

```cpp
WMX3APIFUNC SetWatch ( unsigned int channel , ApiBufferWatch * pWatch )
```

## Documentation

```cpp
WMX3APIFUNC SetWatch ( unsigned int channel , ApiBufferWatch * pWatch )
```

Source: classwmx3_api_1_1_api_buffer.html#ad96ceaf70a68643c35e5574dc191405f

Set watch options for an API buffer. The watch function will stop the buffer execution when an error is detected.

Parameters [in] channel The API buffer channel to set the watch options. [in] pWatch A pointer to an object of the ApiBufferWatch that contains the watch options for the API buffer.

Remarks

This function will set the watch options of an API buffer channel. When the watch function is enabled, the API buffer will stop execution of API functions in the buffer when one of the watched axes are in the servo off, offline, amp alarm,
or limit switch triggered states. The watched axes are checked for these states every communication cycle.

When an watch error occurs, the API buffer will stop executing additional API functions, but the motion from API functions that have already been executed will not stop.

The watch options can be configured to execute another API buffer channel when an watch error occurs. The API buffer channel that is executed this way typically contains an error handling routine, such as stopping all axes or generating an
emergency stop.

Watch function statuses, such as whether the watch error has occurred, the error code of the watch error, and the axis that triggered the watch error, can be obtained using the GetStatus function.

The watch function is disabled by default.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
