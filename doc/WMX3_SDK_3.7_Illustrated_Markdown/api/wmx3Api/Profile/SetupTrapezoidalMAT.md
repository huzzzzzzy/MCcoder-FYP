# wmx3Api::Profile::SetupTrapezoidalMAT

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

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
