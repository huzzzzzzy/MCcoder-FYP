# wmx3Api::Config::SetFlightRecorderPath

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetFlightRecorderPath
- SetFlightRecorderPath
- wmx3Api::Config
- WMX3APIFUNC SetFlightRecorderPath(char *pPath);
- Config
- WMX3APIFUNC SetFlightRecorderPath(wchar_t *pPath);

## Signatures

```cpp
WMX3APIFUNC SetFlightRecorderPath ( char * pPath )
```

```cpp
WMX3APIFUNC SetFlightRecorderPath ( wchar_t * pPath )
```

## Overload 1

```cpp
WMX3APIFUNC SetFlightRecorderPath ( char * pPath )
```

Source: classwmx3_api_1_1_config.html#a5fc88a0189193ba7471e4a8ecf1cbd08

Set the file path to save the flight recorder data to.

Parameters [in] pPath A zero-terminated string that contains the absolute file path to save the flight recorder to.

Remarks

This function can be used to change the directory to save the flight recorder data to. By default, flight recorder data is saved to the root of the C drive ("C:\").

The directory specified must be an absolute file path. The string may or may not be terminated with a backslash.

## Overload 2

```cpp
WMX3APIFUNC SetFlightRecorderPath ( wchar_t * pPath )
```

Source: classwmx3_api_1_1_config.html#a3b61c05311efe46af8a2a8e080351f6e

Set the file path to save the flight recorder data to.

Parameters [in] pPath A zero-terminated string that contains the absolute file path to save the flight recorder to.

Remarks

This function is a variation of SetFlightRecorderPath that accepts a wchar_t array for the file path string. Use this function when using Unicode character sets.
