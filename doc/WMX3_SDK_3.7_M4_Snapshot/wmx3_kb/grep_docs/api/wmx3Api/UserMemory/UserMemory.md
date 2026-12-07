# wmx3Api::UserMemory::UserMemory

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::UserMemory
- UserMemory
- wmx3Api::UserMemory

## Signatures

```cpp
UserMemory ( WMX3Api *f)
```

```cpp
UserMemory (const UserMemory &src)
```

```cpp
UserMemory ()
```

## Overload 1

```cpp
UserMemory ( WMX3Api *f)
```

Source: classwmx3_api_1_1_user_memory.html#a06c8b9e0905859169dd03f812995ccaa

Constructor to initialize an object of this class. The device created by the WMX3Api object passed to this constructor is used to execute API functions. Also see Devices .

## Overload 2

```cpp
UserMemory ()
```

Source: classwmx3_api_1_1_user_memory.html#ae9056f9296e10cd7fc15d725974adb5e

Constructor to initialize an object of this class with a self device. Also see Self Devices .

## Overload 3

```cpp
UserMemory (const UserMemory &src)
```

Source: classwmx3_api_1_1_user_memory.html#a8b9fae4c6b26da3be704b55cf222e5e4

Copy constructor to initialize an object of this class based on an existing object of this class. Also see Copy Operators .
