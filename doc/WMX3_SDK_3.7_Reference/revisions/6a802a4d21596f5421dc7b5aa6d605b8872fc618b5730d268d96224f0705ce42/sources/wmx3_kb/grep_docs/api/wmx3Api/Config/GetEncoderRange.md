# wmx3Api::Config::GetEncoderRange

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Config

Aliases:
- wmx3Api::Config::GetEncoderRange
- GetEncoderRange
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetEncoderRange ( int axis , bool * pEnable , int * pEncoderRangeLow , int * pEncoderRangeHigh )
```

## Documentation

```cpp
WMX3APIFUNC GetEncoderRange ( int axis , bool * pEnable , int * pEncoderRangeLow , int * pEncoderRangeHigh )
```

Source: classwmx3_api_1_1_config.html#a0a69b4487eaf330b0e3a4bc9445ca655

Get the encoder range mode and encoder range of an axis.

This function gets the Encoder Range Mode , Encoder Range Low , and Encoder Range High parameters.

Parameters [in] axis The axis to get the encoder range mode and encoder range. [in] pEnable A pointer to a bool variable that will contain the encoder range mode. [in] pEncoderRangeLow A pointer to an int variable that will contain the
encoder range low. [in] pEncoderRangeHigh A pointer to an int variable that will contain the encoder range high.
