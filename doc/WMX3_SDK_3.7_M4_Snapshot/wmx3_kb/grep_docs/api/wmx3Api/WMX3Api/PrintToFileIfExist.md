# wmx3Api::WMX3Api::PrintToFileIfExist

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::PrintToFileIfExist
- PrintToFileIfExist
- wmx3Api::WMX3Api
- static WMX3APIFUNC PrintToFileIfExist(const char* filePath, const char * format, ...);
- static WMX3APIFUNC PrintToFileIfExist(const wchar_t* filePath, const wchar_t * format, ...);
- WMX3Api

## Signatures

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const char * filePath , const char * format , ... ) static
```

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const wchar_t * filePath , const wchar_t * format , ... ) static
```

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const char * filePath , int charsToPrint , const char * buff ) static
```

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const wchar_t * filePath , int charsToPrint , const wchar_t * buff ) static
```

## Overload 1

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const char * filePath , const char * format , ... ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aab15e787d70278a0124a5fdd5fb0d0ea

Append a string to a file.

Parameters [in] filePath A char array that contains the file path of the file to append to as a null-terminated string. [in] format The char string to append. This argument can contain format specifiers followed by additional arguments in
the same manner as the C/C++ printf() function.

Remarks

This function appends a formatted string to a file. If the file does not exist, an error is returned.

The char string after formatting must be 1024 characters or less. If the char string after formatting exceeds 1024 characters, the BufferTooSmall error is returned.

This function is static, and may be called without declaring an instance of this class or creating a device.

## Overload 2

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const char * filePath , int charsToPrint , const char * buff ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a86c58d5d156f99c7fecd9e4bb475249f

Append a string to a file.

Parameters [in] filePath A char array that contains the file path of the file to append to as a null-terminated string. [in] charsToPrint The number of characters to print from the string specified to buff. [in] buff The null-terminated
char string to print to file.

Remarks

This function appends a string to file. If the file does not exist, an error is returned.

Characters are printed to file until charsToPrint characters are printed or the end of the string (the null terminator) is reached, whichever comes first.

There is no limit to the number of characters that can be printed with each function call. However, format specifiers cannot be specified.

This function is static, and may be called without declaring an instance of this class or creating a device.

## Overload 3

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const wchar_t * filePath , const wchar_t * format , ... ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aa644c3a2a6050e604c8c7813ccc5eb14

Append a string to a file.

Parameters [in] filePath A wchar_t array that contains the file path of the file to append to as a null-terminated string. [in] format The wchar_t string to append. This argument can contain format specifiers followed by additional
arguments in the same manner as the C/C++ printf() function.

Remarks

This function is a variation of PrintToFileIfExist that accepts a wchar_t string. Use this function whne using Unicode character sets.

The wchar_t string after formatting must be 1024 characters or less. If the wchar_t string after formatting exceeds 1024 characters, the BufferTooSmall error is returned.

This function is static, and may be called without declaring an instance of this class or creating a device.

## Overload 4

```cpp
static WMX3APIFUNC PrintToFileIfExist ( const wchar_t * filePath , int charsToPrint , const wchar_t * buff ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a28b40c14769da6e78b38a7800655dda6

Append a string to a file.

Parameters [in] filePath A wchar_t array that contains the file path of the file to append to as a null-terminated string. [in] charsToPrint The number of wchar_t characters to print from the string specified to buff. [in] buff The
null-terminated wchar_t string to print to file.

Remarks

This function is a variation of PrintToFileIfExist(const char* filePath, int charsToPrint, const char* buff) that accepts a wchar_t string. Use this function whne using Unicode character sets.

This function is static, and may be called without declaring an instance of this class or creating a device.
