# wmx3Api::WMX3Api::PrintToServerConsole

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::PrintToServerConsole
- PrintToServerConsole
- wmx3Api::WMX3Api
- WMX3APIFUNC PrintToServerConsole(const char * format, ...);
- WMX3APIFUNC PrintToServerConsole(const wchar_t * format, ...);
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC PrintToServerConsole ( const char * format , ... )
```

```cpp
WMX3APIFUNC PrintToServerConsole ( const wchar_t * format , ... )
```

## Overload 1

```cpp
WMX3APIFUNC PrintToServerConsole ( const char * format , ... )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aedd1199a79970056eed66d1011ec801f

Print a message to the Console Screen .

Parameters [in] format The char string to print. This argument can contain format specifiers followed by additional arguments in the same manner as the C/C++ printf() function.

Remarks

This function signals the engine to print a formatted string to the Rtx Server Console. The Rtx Server Console is a component of the RTX operating system that displays messages to the user in Windows space.

## Overload 2

```cpp
WMX3APIFUNC PrintToServerConsole ( const wchar_t * format , ... )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#abb8dd6effa7657388ee0ab07253f7e5e

Print a message to the Console Screen .

Parameters [in] format The wchar_t string to print. This argument can contain format specifiers followed by additional arguments in the same manner as the C/C++ printf() function.

Remarks

This function is a variation of PrintToServerConsole that accepts a wchar_t string for the formatted string. Use this function whne using Unicode character sets.
