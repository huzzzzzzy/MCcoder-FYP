# wmx3Api::AdvMotion::GetSplineBytesPerPoint

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::GetSplineBytesPerPoint
- GetSplineBytesPerPoint
- WMX3APIFUNC GetSplineBytesPerPoint(unsigned int *pBytes);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC GetSplineBytesPerPoint ( unsigned int * pBytes )
```

## Documentation

```cpp
WMX3APIFUNC GetSplineBytesPerPoint ( unsigned int * pBytes )
```

Source: classwmx3_api_1_1_adv_motion.html#a13e2c8de2acc95ed6f5ae68daf6ea2a3

Get the number of bytes required per point data in the spline execution buffer memory.

Parameters [out] pBytes A pointer to an unsigned int that will contain the number of bytes of memory required per point data.

Remarks

This function obtains the number of bytes of memory required to store one point data in the spline execution buffer memory. This can be used to calculate the number of bytes of buffer memory required to store a particular number of points.
For example, if this function returns 192, the number of bytes required to store 100000 points is 192*100000 = 19200000, or approximately 18.3MB.
