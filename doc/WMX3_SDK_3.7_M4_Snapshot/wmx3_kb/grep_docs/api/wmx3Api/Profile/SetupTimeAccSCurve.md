# wmx3Api::Profile::SetupTimeAccSCurve

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupTimeAccSCurve
- SetupTimeAccSCurve
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTimeAccSCurve (double velocity , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTimeAccSCurve (double velocity , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a92222f0ee712392c73d46795d3e62d51

Function that returns an object of this class with the parameters that are used by the TimeAccSCurve profile set as specified by the function arguments.
