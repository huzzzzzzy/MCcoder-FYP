# wmx3Api::ecApi::Ecat::Ecat

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::Ecat
- Ecat
- wmx3Api::ecApi::Ecat

## Signatures

```cpp
Ecat ( WMX3Api *f)
```

```cpp
Ecat (const Ecat &src)
```

```cpp
Ecat ()
```

```cpp
Ecat ( DeviceType::T type)
```

## Overload 1

```cpp
Ecat ( DeviceType::T type)
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a5501d421c22486163857ee5870a154ab

Constructor to initialize an object of this class with a self device of the specified device type. Also see Self Devices .

## Overload 2

```cpp
Ecat ( WMX3Api *f)
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aefcbcdd2771171ad38150ed070de9d29

Constructor to initialize an object of this class. The device created by the WMX3Api object passed to this constructor is used to execute API functions. Also see Devices .

## Overload 3

```cpp
Ecat ()
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a41ef3df552b4e0c4d70ae46c32a15c2a

Constructor to initialize an object of this class with a self device. Also see Self Devices .

## Overload 4

```cpp
Ecat (const Ecat &src)
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a8abd959d469b8d2d94e7523dc65fb74a

Copy constructor to initialize an object of this class based on an existing object of this class. Also see Copy Operators .
