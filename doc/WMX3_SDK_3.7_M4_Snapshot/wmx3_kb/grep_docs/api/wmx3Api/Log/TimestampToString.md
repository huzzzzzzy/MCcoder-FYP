# wmx3Api::Log::TimestampToString

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::TimestampToString
- TimestampToString
- wmx3Api::Log
- Log

## Signatures

```cpp
static WMX3APIFUNC TimestampToString ( long long timestamp , char * pString , unsigned int size ) static
```

```cpp
static WMX3APIFUNC TimestampToString ( long long timestamp , wchar_t * pString , unsigned int size ) static
```

## Overload 1

```cpp
static WMX3APIFUNC TimestampToString ( long long timestamp , char * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1_log.html#a5acc4cc32fd13188e5757670a4a3faac

Get a string representation of a timestamp.

Parameters [in] timestamp The timestamp to convert to a string. [out] pString A char array that will contain the string representation of the timestamp. [in] size The size of the pString char array in number of characters.

Remarks

The timestamp is the number 100-ns ticks since 1 January 1601 00:00:00 UTC.

The timestamp member of the ApiLogInfo class can be passed to this function.

The returned string will be in the format "YYYY-MM-DD HH:mm:SS.sss" (sss is the number of milliseconds) in the local system time.

## Overload 2

```cpp
static WMX3APIFUNC TimestampToString ( long long timestamp , wchar_t * pString , unsigned int size ) static
```

Source: classwmx3_api_1_1_log.html#a4842a00dea7a047b8941626d29b36bb3

Get a string representation of a timestamp.

Parameters [in] timestamp The timestamp to convert to a string. [out] pString A wchar_t array that will contain the string representation of the timestamp. [out] size The size of the pString wchar_t array in number of characters.

Remarks

This function is a variation of TimestampToString that accepts a wchar_t array. Use this function when using Unicode character sets.
