# wmx3Api::ecApi::Ecat::ErrorToString

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::ErrorToString
- ErrorToString
- wmx3Api::ecApi::Ecat
- static ECAPIFUNC ErrorToString(int errCode, char *pString, unsigned int size)
- static ECAPIFUNC ErrorToString(int errCode, wchar_t *pString, unsigned int size)

## Signatures

```cpp
static ECAPIFUNC ErrorToString ( int errCode , char * pString , unsigned int size ) static
```

```cpp
static ECAPIFUNC ErrorToString ( int errCode , wchar_t * pString , unsigned int size ) static
```

## Overload 1

```cpp
static ECAPIFUNC ErrorToString ( int errCode , char * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#acb8f92eae09c92a04960871e3a9c68a0

Get a string representation of the specified error code.

Parameters [in] errCode The error code to get the string representation of. [in] pString A char array that will contain the string representation of the error. [in] size The size of the char array in number of characters.

Remarks

This function returns a string representation of the specified error code. The error code must be defined in the EcErrorCode enum or the ErrorCode enum in the WMX3Api.h header. All errors returned by functions in class Ecat will be defined
in one of these enums. Errors returned by functions in other classes may not be defined in one of these enums, and when such errors are passed to this function, an ErrorCodeNotDefined error will be returned and pString will contain the
string representation of this error.

If pString is too small to contain the entire string representation of the error code, pString will be set to an empty string. An array size of 256 characters will be enough to hold all string representations.

This function is static, and may be called without declaring an instance of the Ecat class or creating a device.

## Overload 2

```cpp
static ECAPIFUNC ErrorToString ( int errCode , wchar_t * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a8fe71755b964f01287cf5742dbdb8d5b

Get a string representation of the specified error code.

Parameters [in] errCode The error code to get the string representation of. [in] pString A wchar_t array that will contain the string representation of the error. [in] size The size of the wchar_t array in number of characters.

Remarks

This function is a variation of ErrorToString that accepts a wchar_t array. Use this function when using Unicode character sets.
