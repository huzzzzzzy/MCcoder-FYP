# wmx3Api::Log::SetIOLogFormat

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetIOLogFormat
- SetIOLogFormat
- WMX3APIFUNC SetIOLogFormat(unsigned int channel, IOLogFormat *pInputIOLogFormat, unsigned int inputIOFormatCount, IOLogFormat *pOutputIOLogFormat, unsigned int outputIOFormatCount);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetIOLogFormat ( unsigned int channel , IOLogFormat * pInputIOLogFormat , unsigned int inputIOFormatCount , IOLogFormat * pOutputIOLogFormat , unsigned int outputIOFormatCount )
```

## Documentation

```cpp
WMX3APIFUNC SetIOLogFormat ( unsigned int channel , IOLogFormat * pInputIOLogFormat , unsigned int inputIOFormatCount , IOLogFormat * pOutputIOLogFormat , unsigned int outputIOFormatCount )
```

Source: classwmx3_api_1_1_log.html#a0a2c768a43f3681a5ea16a987fafe2c3

Set data logging settings for logging I/O data in a custom format. This function is deprecated and is replaced by the SetLog function. This function will be removed in a future version.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] pInputIOLogFormat
A pointer to an array of IOLogFormat objects. Each IOLogFormat object defines a contiguous region of I/O input addresses to log using a particular format. The byte member specifies the starting byte address of the region of I/O inputs to
log. The bit member specifies the starting bit address of the region of I/O inputs to log. The ioFormatType member specifies the format of the logged data. [in] inputIOFormatCount The number of elements in the inputIOLogFormat array. [in]
pOutputIOLogFormat A pointer to an array of IOLogFormat objects. Each IOLogFormat object defines a contiguous region of I/O output addresses to log using a particular format. The byte member specifies the starting byte address of the region
of I/O outputs to log. The bit member specifies the starting bit address of the region of I/O outputs to log. The ioFormatType member specifies the format of the logged data. [in] outputIOFormatCount The number of elements in the
outputIOLogFormat array.

Remarks

This function is an alternate way to log I/O data. This function allows contiguous sequences of I/O to be logged under a single column, whereas the SetIOLog function logs each individual I/O bit under a separate column. This function is
useful when logging I/O data for systems which contain entities that are represented by multiple I/O bits, such as analog I/O modules.
