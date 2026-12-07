# wmx3Api::ProfileType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ProfileType
- ProfileType
- Trapezoidal
- SCurve
- JerkRatio
- Parabolic
- Sin
- AdvancedS
- TrapezoidalMAT
- JerkLimited
- JerkLimitedSCurve
- JerkLimitedAdvancedS
- TwoVelocityTrapezoidal
- TwoVelocitySCurve
- TwoVelocityJerkRatio
- TimeAccTrapezoidal
- TimeAccSCurve
- TimeAccJerkRatio
- TimeAccParabolic
- TimeAccSin
- TimeAccAdvancedS
- ConstantDec
- JerkRatioFixedVelocityT
- JerkRatioFixedVelocityS
- JerkLimitedFixedVelocityT
- JerkLimitedFixedVelocityS
- ParabolicVelocity
- CycleTimeIndependentTrapezoidal
- CycleTimeIndependentSCurve
- CycleTimeIndependentJerkRatio
- CycleTimeIndependentParabolic
- CycleTimeIndependentSin
- CycleTimeIndependentAdvancedS
- CycleTimeIndependentTrapezoidalMAT
- CycleTimeIndependentJerkLimited
- CycleTimeIndependentJerkLimitedSCurve
- CycleTimeIndependentJerkLimitedAdvancedS
- CycleTimeIndependentTwoVelocityTrapezoidal
- CycleTimeIndependentTwoVelocitySCurve
- CycleTimeIndependentTwoVelocityJerkRatio
- CycleTimeIndependentTimeAccTrapezoidal
- CycleTimeIndependentTimeAccSCurve
- CycleTimeIndependentTimeAccJerkRatio
- CycleTimeIndependentTimeAccParabolic
- CycleTimeIndependentTimeAccSin
- CycleTimeIndependentTimeAccAdvancedS
- CycleTimeIndependentParabolicVelocity

Source pages:
- classwmx3_api_1_1_profile_type.html
- classwmx3_api_1_1_profile_type.html
- classwmx3_api_1_1_profile_type.html
- classwmx3_api_1_1_profile_type.html

Enum values:
- wmx3Api::ProfileType::Trapezoidal
- wmx3Api::ProfileType::SCurve
- wmx3Api::ProfileType::JerkRatio
- wmx3Api::ProfileType::Parabolic
- wmx3Api::ProfileType::Sin
- wmx3Api::ProfileType::AdvancedS
- wmx3Api::ProfileType::TrapezoidalMAT
- wmx3Api::ProfileType::JerkLimited
- wmx3Api::ProfileType::JerkLimitedSCurve
- wmx3Api::ProfileType::JerkLimitedAdvancedS
- wmx3Api::ProfileType::TwoVelocityTrapezoidal
- wmx3Api::ProfileType::TwoVelocitySCurve
- wmx3Api::ProfileType::TwoVelocityJerkRatio
- wmx3Api::ProfileType::TimeAccTrapezoidal
- wmx3Api::ProfileType::TimeAccSCurve
- wmx3Api::ProfileType::TimeAccJerkRatio
- wmx3Api::ProfileType::TimeAccParabolic
- wmx3Api::ProfileType::TimeAccSin
- wmx3Api::ProfileType::TimeAccAdvancedS
- wmx3Api::ProfileType::ConstantDec
- wmx3Api::ProfileType::JerkRatioFixedVelocityT
- wmx3Api::ProfileType::JerkRatioFixedVelocityS
- wmx3Api::ProfileType::JerkLimitedFixedVelocityT
- wmx3Api::ProfileType::JerkLimitedFixedVelocityS
- wmx3Api::ProfileType::ParabolicVelocity
- wmx3Api::ProfileType::CycleTimeIndependentTrapezoidal
- wmx3Api::ProfileType::CycleTimeIndependentSCurve
- wmx3Api::ProfileType::CycleTimeIndependentJerkRatio
- wmx3Api::ProfileType::CycleTimeIndependentParabolic
- wmx3Api::ProfileType::CycleTimeIndependentSin
- wmx3Api::ProfileType::CycleTimeIndependentAdvancedS
- wmx3Api::ProfileType::CycleTimeIndependentTrapezoidalMAT
- wmx3Api::ProfileType::CycleTimeIndependentJerkLimited
- wmx3Api::ProfileType::CycleTimeIndependentJerkLimitedSCurve
- wmx3Api::ProfileType::CycleTimeIndependentJerkLimitedAdvancedS
- wmx3Api::ProfileType::CycleTimeIndependentTwoVelocityTrapezoidal
- wmx3Api::ProfileType::CycleTimeIndependentTwoVelocitySCurve
- wmx3Api::ProfileType::CycleTimeIndependentTwoVelocityJerkRatio
- wmx3Api::ProfileType::CycleTimeIndependentTimeAccTrapezoidal
- wmx3Api::ProfileType::CycleTimeIndependentTimeAccSCurve
- wmx3Api::ProfileType::CycleTimeIndependentTimeAccJerkRatio
- wmx3Api::ProfileType::CycleTimeIndependentTimeAccParabolic
- wmx3Api::ProfileType::CycleTimeIndependentTimeAccSin
- wmx3Api::ProfileType::CycleTimeIndependentTimeAccAdvancedS
- wmx3Api::ProfileType::CycleTimeIndependentParabolicVelocity

## Overview

This enumerator class enumerates the profile types. The profile type determines the velocity curve of a motion command. More...

## Enumerator documentation

Part: 1/3

Enumerator: wmx3Api::ProfileType::Trapezoidal
Description: This profile type generates a trapezoid-shaped velocity curve. See also Trapezoidal

Enumerator: wmx3Api::ProfileType::SCurve
Description: This profile type generates a S-shaped velocity curve. See also S-Curve

Enumerator: wmx3Api::ProfileType::JerkRatio
Description: This profile type generates a trapezoid-shaped acceleration curve. The jerk is specified as a ratio between 0 and 1. See also Jerk Ratio

Enumerator: wmx3Api::ProfileType::Parabolic
Description: This profile type generates a parabolic acceleration curve. Parabolic

Enumerator: wmx3Api::ProfileType::Sin
Description: This profile type generates a sine-shaped velocity curve. Sine

Enumerator: wmx3Api::ProfileType::AdvancedS
Description: This profile type generates a S-shaped acceleration curve. Advanced-S

Enumerator: wmx3Api::ProfileType::TrapezoidalMAT
Description: This profile type generates a velocity curve that looks like a trapezoid-shaped velocity curve passed through a moving average filter. Trapezoidal Moving Average Time

Enumerator: wmx3Api::ProfileType::JerkLimited
Description: This profile type generates a trapezoid-shaped acceleration curve. The maximum jerk is specified. Jerk-Limited

Enumerator: wmx3Api::ProfileType::JerkLimitedSCurve
Description: This profile type generates a S-shaped velocity curve. The maximum jerk is specified. Jerk-Limited S-Curve

Enumerator: wmx3Api::ProfileType::JerkLimitedAdvancedS
Description: This profile type generates a S-shaped acceleration curve. The maximum jerk is specified. Jerk-Limited Advanced-S

Enumerator: wmx3Api::ProfileType::TwoVelocityTrapezoidal
Description: This profile type is simliar to the Trapezoidal profile type, except there are two profile velocities. The first velocity must be smaller than the second velocity. The acceleration between the two velocities is constant. Two
Velocity Trapezoidal

Enumerator: wmx3Api::ProfileType::TwoVelocitySCurve
Description: This profile type is similar to the SCurve profile type, except there are two profile velocities. The first velocity must be smaller than the second velocity. The acceleration between the two velocities is constant. Two
Velocity S-Curve

Enumerator: wmx3Api::ProfileType::TwoVelocityJerkRatio
Description: This profile type is similar to the JerkRatio profile type, except there are two profile velocities. The first velocity must be smaller than the second velocity. The acceleration between the two velocities is constant. Two
Velocity Jerk Ratio

Enumerator: wmx3Api::ProfileType::TimeAccTrapezoidal
Description: This profile type is similar to the Trapezoidal profile type, except the acceleration and deceleration are specified in units of time instead. Time Acceleration Trapezoidal

Enumerator: wmx3Api::ProfileType::TimeAccSCurve
Description: This profile type is similar to the SCurve profile type, except the acceleration and deceleration are specified in units of time instead. Time Acceleration S-Curve

Enumerator: wmx3Api::ProfileType::TimeAccJerkRatio
Description: This profile type is similar to the JerkRatio profile type, except the acceleration and deceleration are specified in units of time instead. Time Acceleration Jerk Ratio

Enumerator: wmx3Api::ProfileType::TimeAccParabolic
Description: This profile type is similar to the Parabolic profile type, except the acceleration and deceleration are specified in units of time instead. Time Acceleration Parabolic

Enumerator: wmx3Api::ProfileType::TimeAccSin
Description: This profile type is similar to the Sin profile type, except the acceleration and deceleration are specified in units of time instead. Time Acceleration Sine

Enumerator: wmx3Api::ProfileType::TimeAccAdvancedS
Description: This profile type is similar to the AdvancedS profile type, except the acceleration and deceleration are specified in units of time instead. Time Acceleration Advanced-S

Enumerator: wmx3Api::ProfileType::ConstantDec
Description: This profile type generates a profile that decelerates at a constant rate from the starting velocity to the end velocity. Constant Deceleration

Part: 2/3

Enumerator: wmx3Api::ProfileType::JerkRatioFixedVelocityT
Description: This profile type is similar to the JerkRatio profile type, except the specified velocity is fixed and may not be reduced during the profile calculation to smooth out the extra pulses that do not divide evenly into the profile
shape. Instead, the extra pulses are distributed to the acceleration and deceleration segments using a trapezoidal shape. Jerk Ratio Fixed Velocity T

Enumerator: wmx3Api::ProfileType::JerkRatioFixedVelocityS
Description: This profile type is similar to the JerkRatio profile type, except the specified velocity is fixed and may not be reduced during the profile calculation to smooth out the extra pulses that do not divide evenly into the profile
shape. Instead, the extra pulses are distributed to the acceleration and deceleration segments using a sinusoidal shape. Jerk Ratio Fixed Velocity S

Enumerator: wmx3Api::ProfileType::JerkLimitedFixedVelocityT
Description: This profile type is similar to the JerkLimited profile type, except the specified velocity is fixed and may not be reduced during the profile calculation to smooth out the extra pulses that do not divide evenly into the
profile shape. Instead, the extra pulses are distributed to the acceleration and deceleration segments using a trapezoidal shape. Jerk-Limited Fixed Velocity T

Enumerator: wmx3Api::ProfileType::JerkLimitedFixedVelocityS
Description: This profile type is similar to the JerkLimited profile type, except the specified velocity is fixed and may not be reduced during the profile calculation to smooth out the extra pulses that do not divide evenly into the
profile shape. Instead, the extra pulses are distributed to the acceleration and deceleration segments using a sinusoidal shape. Jerk-Limited Fixed Velocity S

Enumerator: wmx3Api::ProfileType::ParabolicVelocity
Description: This profile type generates a parabolic velocity curve. Parabolic Velocity

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTrapezoidal
Description: This profile type is similar to the Trapezoidal profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentSCurve
Description: This profile type is similar to the SCurve profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentJerkRatio
Description: This profile type is similar to the JerkRatio profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentParabolic
Description: This profile type is similar to the Parabolic profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentSin
Description: This profile type is similar to the Sin profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentAdvancedS
Description: This profile type is similar to the AdvancedS profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTrapezoidalMAT
Description: This profile type is similar to the TrapezoidalMAT profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentJerkLimited
Description: This profile type is similar to the JerkLimited profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentJerkLimitedSCurve
Description: This profile type is similar to the JerkLimitedSCurve profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentJerkLimitedAdvancedS
Description: This profile type is similar to the JerkLimitedAdvancedS profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTwoVelocityTrapezoidal
Description: This profile type is similar to the TwoVelocityTrapezoidal profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Part: 3/3

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTwoVelocitySCurve
Description: This profile type is similar to the TwoVelocitySCurve profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTwoVelocityJerkRatio
Description: This profile type is similar to the TwoVelocityJerkRatio profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTimeAccTrapezoidal
Description: This profile type is similar to the TimeAccTrapezoidal profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTimeAccSCurve
Description: This profile type is similar to the TimeAccSCurve profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTimeAccJerkRatio
Description: This profile type is similar to the TimeAccJerkRatio profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTimeAccParabolic
Description: This profile type is similar to the TimeAccParabolic profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTimeAccSin
Description: This profile type is similar to the TimeAccSin profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentTimeAccAdvancedS
Description: This profile type is similar to the TimeAccAdvancedS profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles

Enumerator: wmx3Api::ProfileType::CycleTimeIndependentParabolicVelocity
Description: This profile type is similar to the ParabolicVelocity profile type, except the generated profile is not affected by the cycle time. Cycle Time Independent Profiles
