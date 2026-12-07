# wmx3Api::Profile::startingVelocity

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::startingVelocity
- startingVelocity
- wmx3Api::Profile
- Profile

## Signatures

```cpp
double startingVelocity
```

## Documentation

```cpp
double startingVelocity
```

Source: classwmx3_api_1_1_profile.html#aebcd4d92f43aaaf47a3464ba37725d41

This parameter determines the initial velocity of the profile.

This parameter must be specified for the following profile types:

Trapezoidal SCurve JerkRatio Parabolic Sin AdvancedS TrapezoidalMAT JerkLimited JerkLimitedSCurve JerkLimitedAdvancedS TwoVelocityTrapezoidal TwoVelocitySCurve TwoVelocityJerkRatio TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio
TimeAccParabolic TimeAccSin TimeAccAdvancedS JerkRatioFixedVelocityT JerkRatioFixedVelocityS JerkLimitedFixedVelocityT JerkLimitedFixedVelocityS

See also Profile Parameters
