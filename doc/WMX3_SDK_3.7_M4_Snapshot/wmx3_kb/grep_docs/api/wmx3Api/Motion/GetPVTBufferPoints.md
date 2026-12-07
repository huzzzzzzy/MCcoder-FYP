# wmx3Api::Motion::GetPVTBufferPoints

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::GetPVTBufferPoints
- GetPVTBufferPoints
- WMX3APIFUNC GetPVTBufferPoints(int axis, unsigned int *pPoints);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC GetPVTBufferPoints ( int axis , unsigned int * pPoints )
```

## Documentation

```cpp
WMX3APIFUNC GetPVTBufferPoints ( int axis , unsigned int * pPoints )
```

Source: classwmx3_api_1_1_motion.html#a4fef616ea52d244d947f78ff0c7c355d

Get the amount of PVT buffer memory currently allocated to an axis.

Parameters [in] axis The axis to read the buffer memory size. [out] pPoints A pointer to an unsigned int that will contain the number of points that can be stored in the buffer memory.

Remarks

This function obtains the amount of PVT buffer memory currently allocated to an axis, in units of points.

To convert the buffer memory size from the number of points to bytes, use the GetPVTBytesPerPoint function.

If no buffer memory has been allocated to the specified channel yet, this function will return 0 in the pPoints parameter.
