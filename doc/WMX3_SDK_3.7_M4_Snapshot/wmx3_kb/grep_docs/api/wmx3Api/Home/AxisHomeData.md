# wmx3Api::Home::AxisHomeData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::AxisHomeData
- AxisHomeData
- Home_AxisHomeData
- Home::AxisHomeData
- distHStoZPulse
- distLStoZPulse
- distMechanicalEndToZPulse
- latchedZPulseEncoder
- latchedLimitSwitchEncoder
- latchedHomeSwitchEncoder
- latchedFirstHomeSwitchEncoder
- latchedTouchProbeEncoder
- distZPulseToMasterZPulse
- distLSToMasterLS
- distHSToMasterHS

Source pages:
- classwmx3_api_1_1_home_1_1_axis_home_data.html
- classwmx3_api_1_1_home_1_1_axis_home_data.html

Qualified members:
- wmx3Api::Home::AxisHomeData::distHStoZPulse :: double distHStoZPulse
- wmx3Api::Home::AxisHomeData::distLStoZPulse :: double distLStoZPulse
- wmx3Api::Home::AxisHomeData::distMechanicalEndToZPulse :: double distMechanicalEndToZPulse
- wmx3Api::Home::AxisHomeData::latchedZPulseEncoder :: double latchedZPulseEncoder
- wmx3Api::Home::AxisHomeData::latchedLimitSwitchEncoder :: double latchedLimitSwitchEncoder
- wmx3Api::Home::AxisHomeData::latchedHomeSwitchEncoder :: double latchedHomeSwitchEncoder
- wmx3Api::Home::AxisHomeData::latchedFirstHomeSwitchEncoder :: double latchedFirstHomeSwitchEncoder
- wmx3Api::Home::AxisHomeData::latchedTouchProbeEncoder :: double latchedTouchProbeEncoder
- wmx3Api::Home::AxisHomeData::distZPulseToMasterZPulse :: double distZPulseToMasterZPulse
- wmx3Api::Home::AxisHomeData::distLSToMasterLS :: double distLSToMasterLS
- wmx3Api::Home::AxisHomeData::distHSToMasterHS :: double distHSToMasterHS

## Overview

This class contains homing related data for a single axis.

## Data members

Data member: double distHStoZPulse
Description: The distance from the home switch position to the Z-pulse (index pulse) position. This value may be negative, in which case the home switch position is greater than the Z-pulse (index pulse) position. This value is zero unless
a homing operation that uses the home switch and the Z-pulse (index pulse) has been completed. For the HSReverseZPulse home type, this value is first calculated when the rising edge of the home switch is detected, and then updated if the
falling edge of the home switch is detected during reverse movement. This value has units of user units.

Data member: double distLStoZPulse
Description: The distance from the limit switch position to the Z-pulse (index pulse) position. This value may be negative, in which case the limit switch position is greater than the Z-pulse (index pulse) position. This value is zero
unless a homing operation that uses the limit switch and the Z-pulse (index pulse) has been completed. This value has units of user units.

Data member: double distMechanicalEndToZPulse
Description: The distance from the mechanical end position to the Z-pulse (index pulse) position. This value may be negative, in which case the mechanical end position is greater than the Z-pulse (index pulse) position. This value is zero
unless a homing operation that uses the mechanical end and the Z-pulse (index pulse) has been completed. This value has units of user units.

Data member: double latchedZPulseEncoder
Description: The Z-pulse (index pulse) encoder count that was latched during homing. This is the raw encoder count at the position where the Z-pulse (index pulse) was detected. It is not affected by the home offset. This value is
automatically updated while homing when using a home type that searches for the Z-pulse (index pulse).

Data member: double latchedLimitSwitchEncoder
Description: The raw encoder count at the position where the limit switch was found during homing. Because this position is latched by software, it is typically not as precise as the Z-pulse (index pulse) or touch probe. This value is
automatically updated while homing when using a home type that searches for the limit switch position.

Data member: double latchedHomeSwitchEncoder
Description: The raw encoder count at the position where the home switch was found during homing. Because this position is latched by software, it is typically not as precise as the Z-pulse (index pulse) or touch probe. This value is
automatically updated while homing when using a home type that searches for the home switch position.

Data member: double latchedFirstHomeSwitchEncoder
Description: The raw encoder count at the position where the first home switch was found during homing. This status is identical to latchedHomeSwitchEncoder , except as follows. This status does not update when the home switch is searched
for the second time when homing using the HSHS home type. This status does not update when searching for the falling edge of the home switch when the home switch is on at the beginning of homing or the limit switch is triggered during
homing, with one exeception as follows. If the home type is HSHS , if the home switch is on at the beginning of homing, this status will update when the falling edge of the home switch is first found.

Data member: double latchedTouchProbeEncoder
Description: The touch probe encoder count that was latched during homing. This is the raw encoder count at the position where the touch probe was detected. It is not affected by the home offset. This value is automatically updated when
homing using a home type that searches for the touch probe.

Data member: double distZPulseToMasterZPulse
Description: The distance between the Z-pulse (index pulse) position of the axis and the Z-pulse position of the master axis. This status will contain 0 if the axis is not a sync slave axis, or if the Z-pulse position has not been detected
for the master and slave axes. This value is in user units of the slave axis. This value is automatically updated while homing a pair of gantry axes when using a home type that searches for the Z-pulse.

Data member: double distLSToMasterLS
Description: The distance between the limit switch position of the axis and the limit switch position of the master axis. This status will contain 0 if the axis is not a sync slave axis, or if the limit switch position has not been detected
for the master and slave axes. This value is in user units of the slave axis. This value is automatically updated while homing a pair of gantry axes when using a home type that searches for the limit switch position.

Data member: double distHSToMasterHS
Description: The distance between the home switch position of the axis and the home switch position of the master axis. This status will contain 0 if the axis is not a sync slave axis, or if the home switch position has not been detected
for the master and slave axes. This value is in user units of the slave axis. This value is automatically updated while homing a pair of gantry axes when using a home type that searches for the home switch position.
