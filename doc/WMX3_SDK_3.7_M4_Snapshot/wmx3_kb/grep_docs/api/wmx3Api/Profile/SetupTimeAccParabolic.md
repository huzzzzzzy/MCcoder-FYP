# wmx3Api::Profile::SetupTimeAccParabolic

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupTimeAccParabolic
- SetupTimeAccParabolic
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTimeAccParabolic (double velocity , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTimeAccParabolic (double velocity , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a7d2b141d1245ba4746be2378b55531ed

Function that returns an object of this class with the parameters that are used by the TimeAccParabolic profile set as specified by the function arguments.
