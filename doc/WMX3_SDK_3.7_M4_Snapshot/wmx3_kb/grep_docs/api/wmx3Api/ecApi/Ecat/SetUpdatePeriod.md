# wmx3Api::ecApi::Ecat::SetUpdatePeriod

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SetUpdatePeriod
- SetUpdatePeriod
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SetUpdatePeriod(unsigned int period)

## Signatures

```cpp
ECAPIFUNC SetUpdatePeriod ( unsigned int period )
```

## Documentation

```cpp
ECAPIFUNC SetUpdatePeriod ( unsigned int period )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a3996cd06debbe67ab5bc8bbe6241c7e8

Set the master info update period.

Parameters [in] period New master info update period in unit ms.

Remarks

The default update period of master info is 10ms. Specifying a small period by this API can update master info faster but cost more system resource. If the master info does not need to be updated so often, system resource use can be reduced
by specifying a larger period to reduce the update frequency.
