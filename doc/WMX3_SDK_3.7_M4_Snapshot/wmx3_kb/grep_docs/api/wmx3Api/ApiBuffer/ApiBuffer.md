# wmx3Api::ApiBuffer::ApiBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::ApiBuffer
- ApiBuffer
- wmx3Api::ApiBuffer

## Signatures

```cpp
ApiBuffer ( WMX3Api *f)
```

```cpp
ApiBuffer (const ApiBuffer &src)
```

```cpp
ApiBuffer ()
```

## Overload 1

```cpp
ApiBuffer ( WMX3Api *f)
```

Source: classwmx3_api_1_1_api_buffer.html#ae3c05f5e7f0838d5610d6cd167d93dd8

Constructor to initialize an object of this class. The device created by the WMX3Api object passed to this constructor is used to execute API functions. Also see Devices .

## Overload 2

```cpp
ApiBuffer ()
```

Source: classwmx3_api_1_1_api_buffer.html#a723f53a3e2678b5559c208ab65763eb0

Constructor to initialize an object of this class with a self device. Also see Self Devices .

## Overload 3

```cpp
ApiBuffer (const ApiBuffer &src)
```

Source: classwmx3_api_1_1_api_buffer.html#ac8cd8049178dc9841a926d745809fd12

Copy constructor to initialize an object of this class based on an existing object of this class. Also see Copy Operators .

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
