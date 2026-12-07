# wmx3Api::simuApi::Simu::SetInByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetInByte
- SetInByte
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetInByte ( int byte , unsigned char data )
```

## Documentation

```cpp
SIMUAPIFUNC SetInByte ( int byte , unsigned char data )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a7e51fcdc6f1a56d5949bf90e06e79264

Set the value of a simulator input byte.

Parameters [in] byte The address of the byte to set. [in] data The value to set the byte to.

Remarks

The input byte will be updated during the next communication cycle.
