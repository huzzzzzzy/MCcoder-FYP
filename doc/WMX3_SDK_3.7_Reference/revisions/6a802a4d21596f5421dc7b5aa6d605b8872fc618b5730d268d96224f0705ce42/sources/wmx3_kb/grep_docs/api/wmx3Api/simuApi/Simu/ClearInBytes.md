# wmx3Api::simuApi::Simu::ClearInBytes

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearInBytes
- ClearInBytes
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearInBytes ( int byte , int size )
```

## Documentation

```cpp
SIMUAPIFUNC ClearInBytes ( int byte , int size )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a7aed285d16a4080a183ad10a4bd7668e

Clear the set value of multiple simulator input bytes.

Parameters [in] byte The byte address of the head byte. [in] size The number of bytes to clear.

Remarks

The input bytes will be updated during the next communication cycle.
