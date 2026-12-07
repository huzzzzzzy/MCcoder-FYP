# wmx3Api::Profile::SetupTimeAccTrapezoidal

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupTimeAccTrapezoidal
- SetupTimeAccTrapezoidal
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTimeAccTrapezoidal (double velocity , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTimeAccTrapezoidal (double velocity , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a7323a760a39ebb02ce5ae5f2fe4ebe5c

Function that returns an object of this class with the parameters that are used by the TimeAccTrapezoidal profile set as specified by the function arguments.
