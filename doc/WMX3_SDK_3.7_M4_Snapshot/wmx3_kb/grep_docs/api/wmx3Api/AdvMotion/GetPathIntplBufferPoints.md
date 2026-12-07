# wmx3Api::AdvMotion::GetPathIntplBufferPoints

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::GetPathIntplBufferPoints
- GetPathIntplBufferPoints
- WMX3APIFUNC GetPathIntplBufferPoints(int axis, unsigned int *pPoints);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC GetPathIntplBufferPoints ( int axis , unsigned int * pPoints )
```

## Documentation

```cpp
WMX3APIFUNC GetPathIntplBufferPoints ( int axis , unsigned int * pPoints )
```

Source: classwmx3_api_1_1_adv_motion.html#a027d8c0c8a5ca0313482e379aa1fe941

Get the amount of path interpolation buffer memory currently allocated to an axis.

Parameters [in] axis The axis to read the buffer memory size. [out] pPoints A pointer to an unsigned int that will contain the number of points that can be stored in the buffer memory.

Remarks

This function obtains the amount of path interpolation buffer memory currently allocated to an axis, in units of points (interpolation segments).

To convert the buffer memory size from the number of points to bytes, use the GetPathIntplBytesPerPoint function.

If no buffer memory has been allocated to the specified channel yet, this function will return 0 in the pPoints parameter.
