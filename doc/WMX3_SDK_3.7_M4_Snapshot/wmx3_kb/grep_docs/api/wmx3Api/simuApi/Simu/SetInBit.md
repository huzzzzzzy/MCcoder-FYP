# wmx3Api::simuApi::Simu::SetInBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetInBit
- SetInBit
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetInBit ( int byte , int bit , unsigned char data )
```

## Documentation

```cpp
SIMUAPIFUNC SetInBit ( int byte , int bit , unsigned char data )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a4274e23d00d8b482a8ff49ec3dd091d8

Set the value of a simulator input bit.

Parameters [in] byte The byte address of the bit to set. [in] bit The bit offset of the bit to set. [in] data The value to set the bit to.

Remarks

The input bit will be updated during the next communication cycle.
