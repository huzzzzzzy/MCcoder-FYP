# wmx3Api::Log::SetMLogFormat

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetMLogFormat
- SetMLogFormat
- WMX3APIFUNC SetMLogFormat(unsigned int channel, MLogFormat *pMLogFormat, unsigned int mFormatCount);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetMLogFormat ( unsigned int channel , MLogFormat * pMLogFormat , unsigned int mFormatCount )
```

## Documentation

```cpp
WMX3APIFUNC SetMLogFormat ( unsigned int channel , MLogFormat * pMLogFormat , unsigned int mFormatCount )
```

Source: classwmx3_api_1_1_log.html#a259cc69ddd9e2dbfc57e464c23b4c9cc

Set data logging settings for logging user memory data in a custom format. This function is deprecated and is replaced by the SetLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pMLogFormat A
pointer to an array of MLogFormat objects. Each MLogFormat object defines a contiguous region of user memory addresses to log using a particular format. The byte member specifies the starting byte address of the region of user memory to
log. The bit member specifies the starting bit address of the region of user memory to log. The mFormatType member specifies the format of the logged data. [in] mFormatCount The number of elements in the pMLogFormat array.

Remarks

This function is an alternate way to log user memory data. This function allows contiguous sequences of user memory to be logged under a single column, whereas the SetMLog function logs each individual user memory bit under a separate
column. This function is useful for logging a contiguous segment of user memory that represents a single entity.
