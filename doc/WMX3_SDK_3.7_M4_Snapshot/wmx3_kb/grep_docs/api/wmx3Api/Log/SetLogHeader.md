# wmx3Api::Log::SetLogHeader

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetLogHeader
- SetLogHeader
- WMX3APIFUNC SetLogHeader(unsigned int channel, char **ppLine, unsigned int numLines);
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetLogHeader ( unsigned int channel , char ** ppLine , unsigned int numLines )
```

## Documentation

```cpp
WMX3APIFUNC SetLogHeader ( unsigned int channel , char ** ppLine , unsigned int numLines )
```

Source: classwmx3_api_1_1_log.html#a40f1d6ed56b851583bdfe6d65f8969fc

Set the log header string that is copied to the beginning of the log file.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] ppLine An array
of pointers to null-terminated char arrays. Each null-terminated char array contains one line of the header. [in] numLines The number of elements (pointers to null-terminated char arrays) in the value passed to the "ppLine" parameter. Each
pointer (to a null-terminated char array) contains one line of the header string, so the "numLines" value effectively specifies the number of lines in the header.

Remarks

This function sets the header string that is printed at the beginning of the log file. This function is optional, and it is not necessary to call this function when collecting log data. If this function is not called, no header will be
printed at the beginning of the log file.

The maximum number of lines that may constitute the header is defined by the maxLogHeaderLines constant. The maximum number of characters total in the header (including the new line character at the end of each line) is defined by the
maxLogHeaderBytes constant.

The log header can be removed by calling the ResetLog function. All other log settings and options will also be cleared, and will need to be set again.
