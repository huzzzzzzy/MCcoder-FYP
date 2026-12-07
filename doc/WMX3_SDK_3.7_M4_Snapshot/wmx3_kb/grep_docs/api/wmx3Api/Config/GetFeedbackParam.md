# wmx3Api::Config::GetFeedbackParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetFeedbackParam
- GetFeedbackParam
- WMX3APIFUNC GetFeedbackParam(int axis, FeedbackParam *pParam);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetFeedbackParam ( int axis , FeedbackParam * pParam )
```

## Documentation

```cpp
WMX3APIFUNC GetFeedbackParam ( int axis , FeedbackParam * pParam )
```

Source: classwmx3_api_1_1_config.html#a8d56e4d153d9e984f59598f2c4e04367

Get feedback parameter settings for an axis.

Parameters [in] axis The axis to get the feedback parameters [out] pParam A pointer to an object of the FeedbackParam class that will contain the current feedback parameters of the axis.

See also Parameters - Overview
