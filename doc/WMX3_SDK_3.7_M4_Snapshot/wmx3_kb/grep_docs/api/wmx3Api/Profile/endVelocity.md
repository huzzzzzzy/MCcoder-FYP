# wmx3Api::Profile::endVelocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::endVelocity
- endVelocity
- wmx3Api::Profile
- Profile

## Signatures

```cpp
double endVelocity
```

## Documentation

```cpp
double endVelocity
```

Source: classwmx3_api_1_1_profile.html#a92a043bb2073acf2525a6b3d3476f1fd

This parameter determines the end velocity of the profile.

This parameter must be specified for the following profile types:

Trapezoidal SCurve JerkRatio Parabolic Sin AdvancedS TrapezoidalMAT JerkLimited JerkLimitedSCurve JerkLimitedAdvancedS TwoVelocityTrapezoidal TwoVelocitySCurve TwoVelocityJerkRatio TimeAccTrapezoidal TimeAccSCurve TimeAccJerkRatio
TimeAccParabolic TimeAccSin TimeAccAdvancedS JerkRatioFixedVelocityT JerkRatioFixedVelocityS JerkLimitedFixedVelocityT JerkLimitedFixedVelocityS

See also Profile Parameters
