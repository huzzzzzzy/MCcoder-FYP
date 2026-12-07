# wmx3Api::simuApi::Simu::Simu

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::Simu
- Simu
- wmx3Api::simuApi::Simu

## Signatures

```cpp
Simu ( WMX3Api *f)
```

```cpp
Simu (const Simu &src)
```

```cpp
Simu ()
```

```cpp
Simu ( DeviceType::T type)
```

## Overload 1

```cpp
Simu ( DeviceType::T type)
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#aab885eb3b1d8a2fb3c7a218fe74ed8ae

Constructor to initialize an object of this class with a self device of the specified device type. Also see Self Devices .

## Overload 2

```cpp
Simu ( WMX3Api *f)
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a735771a6d739799df73ee32b45e2face

Constructor to initialize an object of this class. The device created by the WMX3Api object passed to this constructor is used to execute API functions. Also see Devices .

## Overload 3

```cpp
Simu ()
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a2ea46b96006ac59c56acaf6ad7a86471

Constructor to initialize an object of this class with a self device. Also see Self Devices .

## Overload 4

```cpp
Simu (const Simu &src)
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#aea9053a1ee9d8e1e5d9e360c2fbdacce

Copy constructor to initialize an object of this class based on an existing object of this class. Also see Copy Operators .
