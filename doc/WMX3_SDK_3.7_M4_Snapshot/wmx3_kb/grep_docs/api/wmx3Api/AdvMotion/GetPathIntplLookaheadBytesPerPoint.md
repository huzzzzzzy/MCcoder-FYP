# wmx3Api::AdvMotion::GetPathIntplLookaheadBytesPerPoint

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::GetPathIntplLookaheadBytesPerPoint
- GetPathIntplLookaheadBytesPerPoint
- WMX3APIFUNC GetPathIntplLookaheadBytesPerPoint(unsigned int *pBytes);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC GetPathIntplLookaheadBytesPerPoint ( unsigned int * pBytes )
```

## Documentation

```cpp
WMX3APIFUNC GetPathIntplLookaheadBytesPerPoint ( unsigned int * pBytes )
```

Source: classwmx3_api_1_1_adv_motion.html#a3d91165bababe06ce4f94de9e577a1f4

Get the number of bytes required per point data in the path interpolation with look ahead buffer memory.

Parameters [out] pBytes A pointer to an unsigned int that will contain the number of bytes of memory required per point data.

Remarks

This function obtains the number of bytes of memory required to store one point data in the path interpolation with rotation buffer memory. This can be used to calculate the number of bytes of buffer memory required to store a particular
number of points. For example, if this function returns 288, the number of bytes required to store 10000 points is 288*10000 = 2880000, or about 3MB.
