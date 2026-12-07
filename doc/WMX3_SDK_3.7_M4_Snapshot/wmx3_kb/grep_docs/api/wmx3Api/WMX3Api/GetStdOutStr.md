# wmx3Api::WMX3Api::GetStdOutStr

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetStdOutStr
- GetStdOutStr
- static WMX3APIFUNC GetStdOutStr(char* buff, int buffSize, unsigned char* isWideChar, int* strlen);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
static WMX3APIFUNC GetStdOutStr ( char * buff , int buffSize , unsigned char * isWideChar , int * strlen ) static
```

## Documentation

```cpp
static WMX3APIFUNC GetStdOutStr ( char * buff , int buffSize , unsigned char * isWideChar , int * strlen ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a28b1dc74d59db5ec65069b238d1823df

Get the character string stored in the WMX3 engine message output buffer.

Parameters [out] buff A buffer that outputs the character string stored in the message output buffer. [in] buffSize The size of the buffer that outputs the character string stored in the message output buffer. [out] isWideChar If 1, wide
characters are stored in message output buffer. If 0, multibyte characters are stored in the message output buffer. [out] strlen Number of characters in the string that was obtained from the message output buffer.

Remarks

This function gets the string stored in the WMX3 engine message output buffer. By setting "2" to the StdOut key in Module.ini, the WMX3 engine message will be output to the message output buffer. If a value other than "2" is set in the
StdOut key of Module.ini, or if the StdOut key is not set, the WMX3 engine message cannot be acquired with this function. (For details, see the description of Module.ini in GeneralHelp.)

When a string is obtained from the message output buffer using this function, the obtained string is deleted from the message output buffer. If the size of the specified output buffer is smaller than the size of the string stored in the
message output buffer, the substring that can fit in the specified output buffer size is obtained.

If this function is used, resources are reserved in the WMX3 engine, and it is necessary to release the resources by calling the ReleaseStdOut function before the program ends.
