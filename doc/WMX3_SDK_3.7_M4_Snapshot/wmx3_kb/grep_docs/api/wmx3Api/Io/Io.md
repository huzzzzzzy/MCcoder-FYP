# wmx3Api::IO::IO

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::IO
- IO
- wmx3Api::IO

## Signatures

```cpp
IO ( WMX3Api *f)
```

```cpp
IO (const IO &src)
```

```cpp
IO ()
```

## Overload 1

```cpp
IO ( WMX3Api *f)
```

Source: classwmx3_api_1_1_io.html#adc35b0c775daf2e007939aed82ee0444

Constructor to initialize an object of this class. The device created by the WMX3Api object passed to this constructor is used to execute API functions. Also see Devices .

## Overload 2

```cpp
IO ()
```

Source: classwmx3_api_1_1_io.html#a06c53f7ade2c0d7ecfcf0dd43cdf7c2a

Constructor to initialize an object of this class with a self device. Also see Self Devices .

## Overload 3

```cpp
IO (const IO &src)
```

Source: classwmx3_api_1_1_io.html#a3c0a7df4c07fff45193c96bafb6f657c

Copy constructor to initialize an object of this class based on an existing object of this class. Also see Copy Operators .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
