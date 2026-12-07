# wmx3Api::Compensation::GetBacklashCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::GetBacklashCompensation
- GetBacklashCompensation
- WMX3APIFUNC GetBacklashCompensation(int axis, BacklashCompensationData *pBacklashCompData);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC GetBacklashCompensation ( int axis , BacklashCompensationData * pBacklashCompData )
```

## Documentation

```cpp
WMX3APIFUNC GetBacklashCompensation ( int axis , BacklashCompensationData * pBacklashCompData )
```

Source: classwmx3_api_1_1_compensation.html#a76516990a310682f06b144d2bdd242d6

Get backlash compensation parameters.

Parameters [in] axis The axis to get the backlash compensation parameters. [out] pBacklashCompData A pointer to a BacklashCompensationData object that will contain the backlash compensation parameters.

Remarks

This function obtains the backlash compensation parameters and whether or not backlash compensation is enabled for an axis.
