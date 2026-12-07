# wmx3Api::simuApi::Simu::ClearInBit

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearInBit
- ClearInBit
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearInBit ( int byte , int bit )
```

## Documentation

```cpp
SIMUAPIFUNC ClearInBit ( int byte , int bit )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a548c2902ebbc4c70b096a5b4963b9ae3

Clear the set value of a simulator input bit.

Parameters [in] byte The byte address of the bit to clear. [in] bit The bit offset of the bit to clear.

Remarks

The input bit will be updated during the next communication cycle.
