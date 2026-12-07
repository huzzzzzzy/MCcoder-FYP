# wmx3Api::EventControl::GetPSOConfig

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetPSOConfig
- GetPSOConfig
- WMX3APIFUNC GetPSOConfig(unsigned int channel, ComparisonType::T *pType, ComparatorSource *pSource,PSOOutput *pOutput, double *pMinDurationMilliseconds, PSOOption *pOption = NULL);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetPSOConfig ( unsigned int channel , ComparisonType::T * pType , ComparatorSource * pSource , PSOOutput * pOutput , double * pMinDurationMilliseconds , PSOOption * pOption = NULL )
```

## Documentation

```cpp
WMX3APIFUNC GetPSOConfig ( unsigned int channel , ComparisonType::T * pType , ComparatorSource * pSource , PSOOutput * pOutput , double * pMinDurationMilliseconds , PSOOption * pOption = NULL )
```

Source: classwmx3_api_1_1_event_control.html#a6bf02eb134fd441eca70e4caffdc789f

Get parameters for a position synchronous output channel.

Parameters [in] channel The channel of the position synchronous output. The number of available channels is contained in the maxPsoChannel constant. [out] pType A pointer to a ComparisonType that will contain the type of comparison to
perform. [out] pSource A pointer to a ComparatorSource class object that specifies the source to use for the comparison. [out] pOutput A pointer to an PSOOutput class object that specifies the type and address of the output to set based on
the result of the comparison. [out] pMinDurationMilliseconds A pointer to a double that will contain the duration to keep the output set when the comparison changes from true to false, in units of milliseconds. [out] pOption An optional
argument that is a pointer to a class that will return additional position synchronous output options.

## SDK 3.7 项目用法

- [pso](../../../guide/sdk37-compat/pso.md)
