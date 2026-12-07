# wmx3Api::IO::GetOutBitMaskMode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutBitMaskMode
- GetOutBitMaskMode
- WMX3APIFUNC GetOutBitMaskMode(bool* pEnable);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutBitMaskMode ( bool * pEnable )
```

## Documentation

```cpp
WMX3APIFUNC GetOutBitMaskMode ( bool * pEnable )
```

Source: classwmx3_api_1_1_io.html#ae7dee3dec3931f3b5fff550a8e198f12

Get the bitmask mode of output.

Parameters [out] pEnable If FALSE, bitmask mode is disabled. If TRUE, bitmask mode is enabled.

Remarks

When the bitmask function is enabled, output operations using IoApi are only valid for bits for which the bitmask is enabled(1).

The default value for all bitmasks is enabled(1).

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
