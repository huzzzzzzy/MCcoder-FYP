# wmx3Api::AdvMotion::StartCoordinatedPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartCoordinatedPos
- StartCoordinatedPos
- wmx3Api::AdvMotion
- WMX3APIFUNC StartCoordinatedPos(CoordinatedPosCommand *pPosCommand);
- WMX3APIFUNC StartCoordinatedPos(unsigned int numCommands, CoordinatedPosCommand *pPosCommand);
- WMX3APIFUNC StartCoordinatedPos(CoordinatedJerkRatioPosCommand *pPosCommand);

## Signatures

```cpp
WMX3APIFUNC StartCoordinatedPos ( CoordinatedPosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC StartCoordinatedPos ( unsigned int numCommands , CoordinatedPosCommand * pPosCommand )
```

```cpp
WMX3APIFUNC StartCoordinatedPos ( CoordinatedJerkRatioPosCommand * pPosCommand )
```

## Overload 1

```cpp
WMX3APIFUNC StartCoordinatedPos ( CoordinatedJerkRatioPosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_adv_motion.html#a8358e514276a6466d5bd10d9ec2dd750

Start an interpolation between two or more axes, where one axis executes a normal position command and the remaining axes travel the specified distances in the same amount of time.

Parameters [in] pPosCommand A pointer to a CoordinatedJerkRatioPosCommand that contains the coordinated position command parameters.

Remarks

This function executes coordinated motion for two or more axes. The first axis executes a regular position command with the specified profile, and the remaining axes travel the specified distances in the same time as the first axis position
command. Each remaining axis accelerates at the specified acceleration, stops accelerating at a velocity calculated from the movement distance and acceleration, and decelerates at the same magnitude at the specified acceleration to finish
the motion in the same time as the first axis. If it is impossible to finish the motion in the same time as the first axis with the specified acceleration, the acceleration is increased. The acceleration and deceleration segments will have
velocity profile that is partway between trapezoidal and S-curve depending on the specified jerk ratio (the jerk ratio is the ratio between 0 and 1 for which the acceleration changes during the acceleration and deceleration segments).

The following plot shows how the velocity profile of one of the remaining axes changes as the movement distance is increased while keeping the acceleration fixed. The jerk ratio is set to 0 (same as the trapezoidal profile) so that the
shape of the profile can be easily seen.

Compared to the StartCoordinatedPos(CoordinatedPosCommand *pPosCommand) function, it is possible to specify multiple follower axes, and the velocity profiles of the follower axes are calculated differently.

## Overload 2

```cpp
WMX3APIFUNC StartCoordinatedPos ( CoordinatedPosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_adv_motion.html#aa4399c73e2d93fc86cf5b0fa8375fb04

Start an interpolation between two axes, where one axis executes a normal position command and the second axis travels a specified distance in the same amount of time.

Parameters [in] pPosCommand A pointer to a CoordinatedPosCommand that contains the coordinated position command parameters.

Remarks

This function executes coordinated motion for two axes. The first axis executes a regular position command with the specified profile, and the second axis travels the specified distance in the same time as the first axis position command.
The velocity of the second axis increases at a constant rate until the midpoint, and then decreases at a constant rate until the axis reaches the target position. The axis2SmoothRatio can be specified to convert that amount of the second
axis velocity profile into a parabolic profile.

The following plot shows the second axis velocity profile when the axis2SmoothRatio is 0.

The following plot shows the second axis velocity profile when the axis2SmoothRatio is 0.5.

The following plot shows the second axis velocity profile when the axis2SmoothRatio is 1.

## Overload 3

```cpp
WMX3APIFUNC StartCoordinatedPos ( unsigned int numCommands , CoordinatedPosCommand * pPosCommand )
```

Source: classwmx3_api_1_1_adv_motion.html#ae35b207000ff791e3ef994df7505ae91

Start multiple interpolations, each between pairs of two axes, where one axis executes a normal position command and the second axis travels a specified distance in the same amount of time.

Parameters [in] numCommands The number of coordinated position commands. Each command controls a pair of two axes. [in] pPosCommand A pointer to an array of objects of the CoordinatedPosCommand class that contain the parameters of the
coordinated position commands. The number of objects in the array must be equal to numCommands.

Remarks

This command executes the StartCoordinatedPos function for multiple axes.
