# wmx3Api::AdvMotion::GetSplineBufferPoints

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::GetSplineBufferPoints
- GetSplineBufferPoints
- WMX3APIFUNC GetSplineBufferPoints(int channel, unsigned int *pPoints);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC GetSplineBufferPoints ( int channel , unsigned int * pPoints )
```

## Documentation

```cpp
WMX3APIFUNC GetSplineBufferPoints ( int channel , unsigned int * pPoints )
```

Source: classwmx3_api_1_1_adv_motion.html#a6c4adb8003d305f209e440bc61221011

Get the amount of buffer memory currently allocated to a spline execution channel.

Parameters [in] channel The spline execution channel. The maximum number of available channels is maxSplineChannel . [out] pPoints A pointer to an unsigned int that will contain the number of points that can be stored in the buffer memory.

Remarks

This function obtains the amount of buffer memory currently allocated to a spline execution channel, in units of points.

To convert the buffer memory size from the number of points to bytes, use the GetSplineBytesPerPoint function.

If no buffer memory has been allocated to the specified channel yet, this function will return 0 in the pPoints parameter.
