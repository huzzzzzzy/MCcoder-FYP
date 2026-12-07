# wmx3Api::WMX3Api::RestartEngine

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::RestartEngine
- RestartEngine
- wmx3Api::WMX3Api
- WMX3APIFUNC RestartEngine(const char* path, unsigned int waitTimeMilliseconds = 0, int core = -1, DWORD_PTR affinityMask = 0);
- WMX3Api
- WMX3APIFUNC RestartEngine(const wchar_t* path, unsigned int waitTimeMilliseconds = 0, int core = -1, DWORD_PTR affinityMask = 0);

## Signatures

```cpp
WMX3APIFUNC RestartEngine ( const char * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

```cpp
WMX3APIFUNC RestartEngine ( const wchar_t * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

## Overload 1

```cpp
WMX3APIFUNC RestartEngine ( const char * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a4fd859e4bc08434652b1abb318468182

Stop the currently running WMX3 engine and then restart the WMX3 engine.

Parameters [in] path The full path of the directory that contains the WMX3 engine (WMX3Engine.rtss). [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait for the engine to start before returning. If no
value is specified or 0 is specified, this function will block until the engine process starts, but will return before the engine fully initializes. If another function is called before the engine is fully initialized, an error will be
returned. The Engine State status obtained by GetStatus can be checked to see the engine has been initialized (this status will contain Idle while the engine has not fully initialized). If a nonzero value is specified, this function will
wait until the engine starts or the specified amount of time elapses. If the engine has not started after waiting for the specified amount of time, the EngineNotStartedInSpecifiedTime error is returned. [in] core An optional argument that
sets the CPU core to run the engine on. The specified core must be assigned to the RTX operating system. If the specified core does not exist or is not assigned to the RTX operating system, the default core will be used instead. This
argument will have no effect if the engine is already running when this function is called. [in] affinityMask An optional argument that can be used to specify more than one CPU core to run the engine on. For example, to run the engine on
CPU cores 0, 1, and 2, the affinity mask should be set to (1 << 0) | (1 << 1) | (1 << 2). The specified cores must be assigned to the RTX operating system. If both "core" and "affinityMask" are specified, the engine will run on all cores
specified in either of these values. This argument will have no effect if the engine is already running when this function is called.

Remarks

This function stops the currently running WMX3 engine and then restarts the WMX3 engine.

This function is equivalent to calling the StopEngine function, waiting until the engine has closed, and then calling the StartEngine function.

When the engine is restarted, all data will be initialized as if the engine is started for the first time. This includes all parameter data, which will be reset to their default values, and all I/O and user memory data, which will be
cleared. All dynamically allocated buffer memory will be released (see Function Calls related Memory Allocation ).

Scenarios in which the user might use this function include the following:

The user wants to change the loaded modules or other engine options without closing all devices. By calling this function, the engine can be restarted with different loaded modules or other engine options. Any existing devices will
automatically reconnect with the engine after it is restarted. If a different version of the engine is started, the existing devices may not be able to reconnect with the engine, and unpredictable behavior may occur.

Unlike most API functions, this function can be called successfully without creating a device with CreateDevice .

This function is blocking, and may take several seconds or more before it returns a value.

## Overload 2

```cpp
WMX3APIFUNC RestartEngine ( const wchar_t * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aee56e1c32bea6e09b2d70f558260d857

Stop the currently running WMX3 engine and then restart the WMX3 engine.

Parameters [in] path The full path of the directory that contains the WMX3 engine (WMX3Engine.rtss). [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait for the engine to start before returning. If no
value is specified or 0 is specified, this function will block until the engine process starts, but will return before the engine fully initializes. If another function is called before the engine is fully initialized, an error will be
returned. The Engine State status obtained by GetStatus can be checked to see the engine has been initialized (this status will contain Idle while the engine has not fully initialized). If a nonzero value is specified, this function will
wait until the engine starts or the specified amount of time elapses. If the engine has not started after waiting for the specified amount of time, the EngineNotStartedInSpecifiedTime error is returned. [in] core An optional argument that
sets the CPU core to run the engine on. The specified core must be assigned to the RTX operating system. If the specified core does not exist or is not assigned to the RTX operating system, the default core will be used instead. This
argument will have no effect if the engine is already running when this function is called. [in] affinityMask An optional argument that can be used to specify more than one CPU core to run the engine on. For example, to run the engine on
CPU cores 0, 1, and 2, the affinity mask should be set to (1 << 0) | (1 << 1) | (1 << 2). The specified cores must be assigned to the RTX operating system. If both "core" and "affinityMask" are specified, the engine will run on all cores
specified in either of these values. This argument will have no effect if the engine is already running when this function is called.

Remarks

This function is a variation of RestartEngine that accepts a wchar_t string for the file path. Use this function when using Unicode character sets.
