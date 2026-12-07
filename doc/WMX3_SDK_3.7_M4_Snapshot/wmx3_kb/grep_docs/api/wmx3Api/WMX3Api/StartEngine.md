# wmx3Api::WMX3Api::StartEngine

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::StartEngine
- StartEngine
- wmx3Api::WMX3Api
- WMX3APIFUNC StartEngine(const char* path, unsigned int waitTimeMilliseconds = 0, int core = -1, DWORD_PTR affinityMask = 0);
- WMX3Api
- WMX3APIFUNC StartEngine(const wchar_t* path, unsigned int waitTimeMilliseconds = 0, int core = -1, DWORD_PTR affinityMask = 0);

## Signatures

```cpp
WMX3APIFUNC StartEngine ( const char * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

```cpp
WMX3APIFUNC StartEngine ( const wchar_t * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

## Overload 1

```cpp
WMX3APIFUNC StartEngine ( const char * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a1c5d4ea51b8b20fcaea20d467e48c216

Start the WMX3 engine without creating a device.

Parameters [in] path The full path of the directory that contains the WMX3 engine (WMX3Engine.rtss). [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait for the engine to start before returning. If no
value is specified or 0 is specified, this function will block until the engine process starts, but will return before the engine fully initializes. If another function is called before the engine is fully initialized, an error will be
returned. The Engine State status obtained by GetStatus can be checked to see the engine has been initialized (this status will contain Idle while the engine has not fully initialized). If a nonzero value is specified, this function will
wait until the engine starts or the specified amount of time elapses. If the engine has not started after waiting for the specified amount of time, the EngineNotStartedInSpecifiedTime error is returned. [in] core An optional argument that
sets the CPU core to run the engine on. The specified core must be assigned to the RTX operating system. If the specified core does not exist or is not assigned to the RTX operating system, the default core will be used instead. This
argument will have no effect if the engine is already running when this function is called. [in] affinityMask An optional argument that can be used to specify more than one CPU core to run the engine on. For example, to run the engine on
CPU cores 0, 1, and 2, the affinity mask should be set to (1 << 0) | (1 << 1) | (1 << 2). The specified cores must be assigned to the RTX operating system. If both "core" and "affinityMask" are specified, the engine will run on all cores
specified in either of these values. This argument will have no effect if the engine is already running when this function is called.

Remarks

This function can starts the WMX3 engine without creating a device. Typically, this function does not need to be called, as the engine is automatically started when the first device is created with the CreateDevice function.

Scenarios in which the user might use this function include the following:

The architecture of the user application requires the engine to be started independently before creating any devices. The user has closed the engine using the StopEngine function while some devices remain open. In this case, calling this
function will start the engine and cause the link to existing devices to be restored so that they may call API functions again.

Unlike most API functions, this function can be called successfully without creating a device with CreateDevice .

This function is blocking, and may take several seconds or more before it returns a value.

## Overload 2

```cpp
WMX3APIFUNC StartEngine ( const wchar_t * path , unsigned int waitTimeMilliseconds = 0 , int core = -1 , DWORD_PTR affinityMask = 0 )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#ac56c10e5cc684fc1a9c1eb229604f23d

Start the WMX3 engine without creating a device.

Parameters [in] path The full path of the directory that contains the WMX3 engine (WMX3Engine.rtss). [in] waitTimeMilliseconds An optional argument that specifies the amount of time to wait for the engine to start before returning. If no
value is specified or 0 is specified, this function will block until the engine process starts, but will return before the engine fully initializes. If another function is called before the engine is fully initialized, an error will be
returned. The Engine State status obtained by GetStatus can be checked to see the engine has been initialized (this status will contain Idle while the engine has not fully initialized). If a nonzero value is specified, this function will
wait until the engine starts or the specified amount of time elapses. If the engine has not started after waiting for the specified amount of time, the EngineNotStartedInSpecifiedTime error is returned. [in] core An optional argument that
sets the CPU core to run the engine on. The specified core must be assigned to the RTX operating system. If the specified core does not exist or is not assigned to the RTX operating system, the default core will be used instead. This
argument will have no effect if the engine is already running when this function is called. [in] affinityMask An optional argument that can be used to specify more than one CPU core to run the engine on. For example, to run the engine on
CPU cores 0, 1, and 2, the affinity mask should be set to (1 << 0) | (1 << 1) | (1 << 2). The specified cores must be assigned to the RTX operating system. If both "core" and "affinityMask" are specified, the engine will run on all cores
specified in either of these values. This argument will have no effect if the engine is already running when this function is called.

Remarks

This function is a variation of StartEngine that accepts a wchar_t string for the file path. Use this function when using Unicode character sets.
