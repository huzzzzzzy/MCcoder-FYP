# wmx3Api::Config::GetSingleTurn

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetSingleTurn
- GetSingleTurn
- WMX3APIFUNC GetSingleTurn(int axis, bool *pEnable, unsigned int *pEncoderCount);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetSingleTurn ( int axis , bool * pEnable , unsigned int * pEncoderCount )
```

## Documentation

```cpp
WMX3APIFUNC GetSingleTurn ( int axis , bool * pEnable , unsigned int * pEncoderCount )
```

Source: classwmx3_api_1_1_config.html#a1f17b950f4118b1907a601d1c34e10ce

Get the single turn mode and single turn encoder count of an axis.

This function gets the Single Turn Mode and Single Turn Encoder Count parameters.

Parameters [in] axis The axis to set the single turn mode and encoder count. [out] pEnable A pointer to an bool variable that will contain FALSE if single turn mode is disabled for the axis and TRUE if single turn mode is enabled for the
axis. [out] pEncoderCount A pointer to an unsigned int variable that will contain the number of encoder counts that comprise one turn if single turn mode is enabled.

See also Tutorial 4-4: Single turn
