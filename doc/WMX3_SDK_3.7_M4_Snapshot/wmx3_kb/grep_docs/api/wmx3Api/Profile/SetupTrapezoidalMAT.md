# wmx3Api::Profile::SetupTrapezoidalMAT

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupTrapezoidalMAT
- SetupTrapezoidalMAT
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTrapezoidalMAT (double velocity , double acc , double dec , double movingAverageTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTrapezoidalMAT (double velocity , double acc , double dec , double movingAverageTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a52f43df410e47e06f3888d813bbd0f0e

Function that returns an object of this class with the parameters that are used by the TrapezoidalMAT profile set as specified by the function arguments.
