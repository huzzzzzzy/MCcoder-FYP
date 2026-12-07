# wmx3Api::ApiBuffer::IsDeviceValid

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::IsDeviceValid
- IsDeviceValid
- wmx3Api::ApiBuffer
- bool IsDeviceValid();
- ApiBuffer

## Signatures

```cpp
bool IsDeviceValid ( )
```

## Documentation

```cpp
bool IsDeviceValid ( )
```

Source: classwmx3_api_1_1_api_buffer.html#a34ea4027f0c49ec21d6c40544c3a4cb2

Return TRUE if this class object has access to a device, and FALSE otherwise. A device is required to execute most functions in this class. If this function returns FALSE, a device can be created by calling the CreateDevice function from
the WMX3Api object that was passed to the constructor of this class.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
