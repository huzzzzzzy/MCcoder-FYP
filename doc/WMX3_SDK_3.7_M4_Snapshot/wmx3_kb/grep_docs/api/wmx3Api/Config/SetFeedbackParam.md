# wmx3Api::Config::SetFeedbackParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetFeedbackParam
- SetFeedbackParam
- WMX3APIFUNC SetFeedbackParam(int axis, FeedbackParam *pParam, FeedbackParam *pParamError = NULL);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetFeedbackParam ( int axis , FeedbackParam * pParam , FeedbackParam * pParamError = NULL )
```

## Documentation

```cpp
WMX3APIFUNC SetFeedbackParam ( int axis , FeedbackParam * pParam , FeedbackParam * pParamError = NULL )
```

Source: classwmx3_api_1_1_config.html#a7d51a8faf5b86f76022eb150d722c8ae

Set feedback parameter settings for an axis.

Parameters [in] axis The axis to set the feedback parameters. [in] pParam A pointer to an object of the FeedbackParam class that contains the feedback parameters to apply. [out] pParamError An optional argument that returns which parameters
were invalid. Each value inside the FeedbackParam object that is passed to this argument will contain 0 if that parameter was valid and 1 if that parameter was invalid.

See also Parameters - Overview
