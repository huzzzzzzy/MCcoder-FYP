# wmx3Api::CyclicBuffer::CyclicBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::CyclicBuffer
- CyclicBuffer
- wmx3Api::CyclicBuffer

## Signatures

```cpp
CyclicBuffer ( WMX3Api *f)
```

```cpp
CyclicBuffer (const CyclicBuffer &src)
```

```cpp
CyclicBuffer ()
```

## Overload 1

```cpp
CyclicBuffer ( WMX3Api *f)
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a8c7f6055941b753861e099d93648f47c

Constructor to initialize an object of this class. The device created by the WMX3Api object passed to this constructor is used to execute API functions. Also see Devices .

## Overload 2

```cpp
CyclicBuffer ()
```

Source: classwmx3_api_1_1_cyclic_buffer.html#ae58a150341bfe3d615529ad49964ea1b

Constructor to initialize an object of this class with a self device. Also see Self Devices .

## Overload 3

```cpp
CyclicBuffer (const CyclicBuffer &src)
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a502f1b966ad3422e49af7bd6efa01d86

Copy constructor to initialize an object of this class based on an existing object of this class. Also see Copy Operators .
