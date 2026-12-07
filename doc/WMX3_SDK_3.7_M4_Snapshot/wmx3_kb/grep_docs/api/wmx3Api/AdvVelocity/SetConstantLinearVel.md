# wmx3Api::AdvVelocity::SetConstantLinearVel

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvVelocity
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvVelocity::SetConstantLinearVel
- SetConstantLinearVel
- wmx3Api::AdvVelocity
- WMX3APIFUNC SetConstantLinearVel(int masterAxis, int slaveAxis, double centerPos, double minR, double positiveMaxR, double negativeMaxR, double constLinVel, double initVelVariance);

## Signatures

```cpp
WMX3APIFUNC SetConstantLinearVel ( int masterAxis , int slaveAxis , double centerPos , double minR , double positiveMaxR , double negativeMaxR , double constLinVel , double initVelVariance )
```

## Documentation

```cpp
WMX3APIFUNC SetConstantLinearVel ( int masterAxis , int slaveAxis , double centerPos , double minR , double positiveMaxR , double negativeMaxR , double constLinVel , double initVelVariance )
```

Source: classwmx3_api_1_1_adv_velocity.html#a70e7e9ae105b2db85738d47e1e0412f6

Start constant linear velocity control for an axis.

Parameters [in] masterAxis The axis controlling the arm. [in] slaveAxis The axis controlling the disc rotation. [in] centerPos The position of the master axis at the center of the disc. [in] minR The minimum radius below which the slave
axis angular velocity will be constant and equal to constLinVel / minR. This value must be greater than or equal to 1. [in] positiveMaxR The maximum radius in the positive direction of the master axis at which the slave axis angular
velocity should be kept constant. If the radius exceeds this value, the slave axis angular velocity will be constant and equal to constLinVel / positiveMaxR. This value must be greater than or equal to minR. [in] negativeMaxR The maximum
radius in the negative direction of the master axis at which the slave axis angular velocity should be kept constant. If the radius exceeds this value, the slave axis angular velocity will be constant and equal to constLinVel /
negativeMaxR. This value must be greater than or equal to minR. [in] constLinVel The constant surface linear velocity under the arm. [in] initVelVariance If the difference between the slave axis velocity when this API is called and the
slave axis velocity immediately after this API is called exceeds this value, the API will return an error.

Remarks

Constant linear velocity synchronizes the motion of a velocity mode axis with the motion of a position mode axis in such a way that if the velocity mode axis controls the rotation of a wafer or disc and the position mode axis controls the
motion of an arm in a radial direction from the center of the wafer or disc, the velocity of the disc surface immediately below the arm is constant.

Because the slave axis is a rotary axis, it should be set to single turn mode using the SetSingleTurn function. Not doing so will cause the axis feedback position to continue to increase as the axis rotates.

The motion of the position mode axis is unrestricted. The velocity mode axis follows the motion of the position mode axis according to the following formula:

r = distance from the center of the disc of the position mode axis [user units] θ' = angular velocity of disc [radians per second] v c = constant surface linear velocity [user units per second]

θ' = v c / r

velocity of velocity mode axis in units of user units per second = [Single Turn Encoder Count] * θ' / (2π)

The following diagram illustrates the parameters described:

In addition, there are several special areas where the velocity of the velocity axis is different. These areas represent the boundaries of the disc and the center of the disc.

R max_positive = the radius of the disc in the positive direction R max_negative = the radius of the disc in the negative direction; typically, this is equal to R max_positive but can be set to r min if no constant linear velocity control
should be performed while the axis moves in the negative direction from the center of the disc. r min = the radius from the center of the disc below which the velocity of the velocity axis is constant and the disc has an angular velocity of
θ = v c / r min

if r > R max_positive then θ' = v c / R max_positive if r < R max_negative then θ' = v c / R max_negative if r <= R max_negative and |r| < r min then θ' = v c / r min

The following diagram illustrates the parameters described:

The following plot shows the angular velocity of the disc, θ', as a function of r:

When calling this function, the master axis must bein the Position command mode, the slave axis must be in the Velocity command mode. To set the command mode of an axis, use the API function SetAxisCommandMode . In addition, r min must be
greater than or equal to 1, R max_positive must be greater or equal to r min , and R max_negative must be greater or equal to r min .

To prevent a sudden acceleration of the slave axis, set the initVelVariance parameter to a small value. Then, calculate the initial the initial slave axis velocity required using the following formula. Finally, use functions such as
StartVel to accelerate the slave axis to the initial velocity before calling this API.

The slave velocity calculations are as follows:

If the master axis position is greater than centerPos + R max_positive :

slave velocity = (constLinVel / R max_positive ) * (SingleTurnEncoderCount) / (2π)

If the master axis position is less than centerPos - R max_negative :

slave velocity = (constLinVel / R max_negative ) * (SingleTurnEncoderCount) / (2π)

If the master axis position is between centerPos - r min and centerPos + r min

slave velocity = (constLinVel / r min ) * (SingleTurnEncoderCount) / (2π)

If none of the above:

slave velocity = (constLinVel / | master axis position - centerPos |) * (SingleTurnEncoderCount) / (2π)
