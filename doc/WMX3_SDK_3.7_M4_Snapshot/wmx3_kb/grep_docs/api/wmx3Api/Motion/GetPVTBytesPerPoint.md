# wmx3Api::Motion::GetPVTBytesPerPoint

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::GetPVTBytesPerPoint
- GetPVTBytesPerPoint
- WMX3APIFUNC GetPVTBytesPerPoint(unsigned int *pBytes);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC GetPVTBytesPerPoint ( unsigned int * pBytes )
```

## Documentation

```cpp
WMX3APIFUNC GetPVTBytesPerPoint ( unsigned int * pBytes )
```

Source: classwmx3_api_1_1_motion.html#a4eefb5218fad417333c2500d576bd9f5

Get the number of bytes required per point data in the PVT buffer memory.

Parameters [out] pBytes A pointer to an unsigned int that will contain the number of bytes of memory required per point data.

Remarks

This function obtains the number of bytes of memory required to store one point data in the PVT buffer memory. This can be used to calculate the number of bytes of buffer memory required to store a particular number of points. For example,
if this function returns 48, the number of bytes required to store 100000 points is 48*100000 = 4800000, or approximately 4.8MB.
