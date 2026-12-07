# wmx3Api::ApiBuffer::ErrorToString

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::ErrorToString
- ErrorToString
- wmx3Api::ApiBuffer
- static WMX3APIFUNC ErrorToString(int errCode, char *pString, unsigned int size);
- ApiBuffer
- static WMX3APIFUNC ErrorToString(int errCode, wchar_t *pString, unsigned int size);

## Signatures

```cpp
static WMX3APIFUNC ErrorToString ( int errCode , char * pString , unsigned int size ) static
```

```cpp
static WMX3APIFUNC ErrorToString ( int errCode , wchar_t * pString , unsigned int size ) static
```

## Overload 1

```cpp
static WMX3APIFUNC ErrorToString ( int errCode , char * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1_api_buffer.html#a8e6c982ca071233d1bf89493bed7058d

Get a string representation of the specified error code.

Parameters [in] errCode The error code to get the string representation of. [in] pString A char array that will contain the string representation of the error. [in] size The size of the char array in number of characters.

Remarks

This function returns a string representation of the specified error code. The error code must be defined in the ApiBufferErrorCode enum or the ErrorCode enum in the WMX3Api.h header. All errors returned by functions in class ApiBuffer will
be defined in one of these enums. Errors returned by functions in other classes may not be defined in one of these enums, and when such errors are passed to this function, an ErrorCodeNotDefined error will be returned and pString will
contain the string representation of this error.

If pString is too small to contain the entire string representation of the error code, pString will be set to an empty string. An array size of 256 characters will be enough to hold all string representations.

This function is static, and may be called without declaring an instance of the ApiBuffer class or creating a device.

## Overload 2

```cpp
static WMX3APIFUNC ErrorToString ( int errCode , wchar_t * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1_api_buffer.html#a7819300b382c604842291e92d55c5b49

Get a string representation of the specified error code.

Parameters [in] errCode The error code to get the string representation of. [in] pString A wchar_t array that will contain the string representation of the error. [in] size The size of the wchar_t array in number of characters.

Remarks

This function is a variation of ErrorToString that accepts a wchar_t array. Use this function when using Unicode character sets.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
