# wmx3Api::AdvMotion::FreePathIntplBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::FreePathIntplBuffer
- FreePathIntplBuffer
- WMX3APIFUNC FreePathIntplBuffer(int axis);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC FreePathIntplBuffer ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC FreePathIntplBuffer ( int axis )
```

Source: classwmx3_api_1_1_adv_motion.html#acdcda10d50c8c1523bb1b544dd825dc7

Free path interpolation buffer memory for an axis.

Parameters [in] axis The axis to free the buffer memory.

Remarks

This function frees the buffer memory that has been allocated with the CreatePathIntplBuffer function. This allows CreatePathIntplBuffer to be called again to allocate a different amount of memory.

It is not necessary to call this function before exiting the program, as any allocated memory is automatically freed when the WMX3 engine closes.

The freed memory, after a brief delay, will become available for the system to use for another purpose.
