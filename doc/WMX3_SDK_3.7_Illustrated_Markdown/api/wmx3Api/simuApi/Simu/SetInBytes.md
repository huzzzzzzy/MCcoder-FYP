# wmx3Api::simuApi::Simu::SetInBytes

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::SetInBytes
- SetInBytes
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetInBytes ( int byte , int size , unsigned char * pData )
```

## Documentation

```cpp
SIMUAPIFUNC SetInBytes ( int byte , int size , unsigned char * pData )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a7c9af1dada328d207f7e90a4e177879b

Set the value of multiple simulator input bytes.

Parameters [in] byte The byte address of the head byte. [in] size The number of bytes to set. [in] pData A pointer to a char array that contains the values to set the bytes to. The size of the array must be greater than or equal to the size
parameter.

Remarks

The input bytes will be updated during the next communication cycle.
