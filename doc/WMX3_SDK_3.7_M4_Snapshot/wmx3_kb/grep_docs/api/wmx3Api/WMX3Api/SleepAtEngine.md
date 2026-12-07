# wmx3Api::WMX3Api::SleepAtEngine

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::SleepAtEngine
- SleepAtEngine
- WMX3APIFUNC SleepAtEngine(unsigned long microSecond);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC SleepAtEngine ( unsigned long microSecond )
```

## Documentation

```cpp
WMX3APIFUNC SleepAtEngine ( unsigned long microSecond )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#ada2a2249ead2b9e33466e45626cd7b0d

Pauses execution of the current thread until the specified timeout interval elapses.

Parameters [in] microSecond The timeout interval (in microseconds) for which execution is paused. Up to (2^32-1) microseconds can be specified.

Remarks

This function suspends execution of the current thread until the specified timeout interval elapses.

The timeout interval must be set to a value greater than or equal to the minimum timer period of the system on which the engine is running.

If the specified timeout interval is below the minimum timer period, no error is returned and the thread pauses execution for at least the minimum timer period.

Even if the timeout interval is greater than or equal to the minimum timer period, the thread may pause for a minimum of several tens of microseconds.
