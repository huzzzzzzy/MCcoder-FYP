# wmx3Api::simuApi::Simu::ClearInByte

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::ClearInByte
- ClearInByte
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC ClearInByte ( int byte )
```

## Documentation

```cpp
SIMUAPIFUNC ClearInByte ( int byte )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a582f4af759732b867f438abfc358e496

Clear the set value of a simulator input byte.

Parameters [in] byte The address of the byte to clear.

Remarks

The input byte will be updated during the next communication cycle.
