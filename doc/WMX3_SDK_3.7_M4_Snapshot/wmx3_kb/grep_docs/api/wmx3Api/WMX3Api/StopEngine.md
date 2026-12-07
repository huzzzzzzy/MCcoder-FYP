# wmx3Api::WMX3Api::StopEngine

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::StopEngine
- StopEngine
- WMX3APIFUNC StopEngine(unsigned int waitTimeMilliseconds = 0);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC StopEngine ( unsigned int waitTimeMilliseconds = 0 )
```

## Documentation

```cpp
WMX3APIFUNC StopEngine ( unsigned int waitTimeMilliseconds = 0 )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aceca6e7e39e2ce349ac3a268ca2dd666

Stop the currently running WMX3 engine.

Parameters [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait for the engine to stop before returning. If no value is specified or 0 is specified, this function will block until a stop signal is sent to
the engine process, but will return without checking if the engine process has stopped. If a nonzero value is specified, this function will wait until the engine process has stopped before returning.

Remarks

This function stops the WMX3 engine, regardless of whether there were any open devices left. Typically, this function does not need to be called, as the engine is automatically stopped when the last device is closed with the CloseDevice
function.

When the engine is restarted with the StartEngine function, all data will be initialized as if the engine is started for the first time. This includes all parameter data, which will be reset to their default values, and all I/O and user
memory data, which will be cleared. When the engine is stopped, all dynamically allocated buffer memory will be released (see Function Calls related Memory Allocation ).

Scenarios in which the user might use this function include the following:

The user wants to change the loaded modules or other engine options without closing all devices. By calling this function, waiting until the engine stops, and then starting the engine again with the StartEngine function, the loaded modules
or other engine options can be changed. Any existing devices will automatically reconnect with the engine after it is restarted. If a different version of the engine is started, the existing devices may not be able to reconnect with the
engine, and unpredictable behavior may occur.

Unlike most API functions, this function can be called successfully without creating a device with CreateDevice .

This function is blocking, and may take several seconds or more before it returns a value.
