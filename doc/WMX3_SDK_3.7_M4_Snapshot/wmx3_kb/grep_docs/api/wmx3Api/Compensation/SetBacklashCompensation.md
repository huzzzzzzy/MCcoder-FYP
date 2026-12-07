# wmx3Api::Compensation::SetBacklashCompensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::SetBacklashCompensation
- SetBacklashCompensation
- WMX3APIFUNC SetBacklashCompensation(int axis, BacklashCompensationData *pBacklashCompData);
- wmx3Api::Compensation
- Compensation

## Signatures

```cpp
WMX3APIFUNC SetBacklashCompensation ( int axis , BacklashCompensationData * pBacklashCompData )
```

## Documentation

```cpp
WMX3APIFUNC SetBacklashCompensation ( int axis , BacklashCompensationData * pBacklashCompData )
```

Source: classwmx3_api_1_1_compensation.html#a8740ffee7e84cf3b9d4f43c57b180831

Set backlash compensation parameters.

Parameters [in] axis The axis to set the backlash compensation parameters. [in] pBacklashCompData A pointer to a BacklashCompensationData object that contains the backlash compensation parameters.

Remarks

Backlash compensation will apply an offset based on the direction of motion. Parameters determine whether this offset is applied immediately upon changing direction, or if it is applied more gradually over a short distance after changing
direction.

If backlash compensation is currently enabled, it must be disabled with the DisableBacklashCompensation function before the backlash compensation parameters can be changed with this function.

The current backlash compensation parameters and whether backlash compensation is enabled for an axis can be obtained using the GetBacklashCompensation function. The current offset applied by backlash compenation is stored in compensation
in the CoreMotionStatus structure obtained by the GetStatus function.

See also Backlash Compensation
