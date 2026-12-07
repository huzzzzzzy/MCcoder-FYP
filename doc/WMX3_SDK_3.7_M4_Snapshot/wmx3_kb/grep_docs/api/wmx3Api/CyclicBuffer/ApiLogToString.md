# wmx3Api::CyclicBuffer::ApiLogToString

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::ApiLogToString
- ApiLogToString
- wmx3Api::CyclicBuffer
- static WMX3APIFUNC ApiLogToString(unsigned char *pLogData, unsigned int logDataSize, char *pString, unsigned int size);
- CyclicBuffer
- static WMX3APIFUNC ApiLogToString(unsigned char *pLogData, unsigned int logDataSize, wchar_t *pString, unsigned int size);

## Signatures

```cpp
static WMX3APIFUNC ApiLogToString ( unsigned char * pLogData , unsigned int logDataSize , char * pString , unsigned int size ) static
```

```cpp
static WMX3APIFUNC ApiLogToString ( unsigned char * pLogData , unsigned int logDataSize , wchar_t * pString , unsigned int size ) static
```

## Overload 1

```cpp
static WMX3APIFUNC ApiLogToString ( unsigned char * pLogData , unsigned int logDataSize , char * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a19e7055f128073bb3addde2ce7a9c85c

Get a string representation of the raw data of an API log.

Parameters [in] pLogData A char array containing the raw data. [in] logDataSize The size of the pLogData char array. This size must be equal to or greater than the size of the raw data. [out] pString A char array that will contain the
string representation of the raw data of the API log. [in] size The size of the pString char array in number of characters.

Remarks

This function converts the raw data for one API function call that was extracted from the API log with the GetApiLogData function.

See also Extracting the API Log Information

## Overload 2

```cpp
static WMX3APIFUNC ApiLogToString ( unsigned char * pLogData , unsigned int logDataSize , wchar_t * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1_cyclic_buffer.html#ae12befa16763adc9003365b81f4c46e1

Get a string representation of the raw data of an API log.

Parameters [in] pLogData A char array containing the raw data. [in] logDataSize The size of the char array. This size must be equal to or greater than the size of the raw data. [out] pString A wchar_t array that will contain the string
representation of the raw data of the API log. [out] size The size of the pString wchar_t array in number of characters.

Remarks

This function is a variation of ApiLogToString that accepts a wchar_t array. Use this function when using Unicode character sets.
