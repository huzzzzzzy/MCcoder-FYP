# wmx3Api::AdvMotion::OverridePathIntplVelocityMultiplier

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::OverridePathIntplVelocityMultiplier
- OverridePathIntplVelocityMultiplier
- wmx3Api::AdvMotion::OverridePathIntplVelocityMultiplier(int axis, double multiplier) ; "WMX3APIFUNC OverridePathIntplVelocityMultiplier(int axis, double multiplier);"
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC OverridePathIntplVelocityMultiplier ( int axis , double multiplier )
```

## Documentation

```cpp
WMX3APIFUNC OverridePathIntplVelocityMultiplier ( int axis , double multiplier )
```

Source: classwmx3_api_1_1_adv_motion.html#a2843219147fb9a09161e977906f39646

Override a path interpolation motion using a velocity multiplier.

Parameters [in] axis The axis executing the path interpolation. [in] multiplier The velocity multiplier to apply.

Remarks

This function can be called while executing a path interpolation to change the profile velocity by the specified factor. The interpolating axes will accelerate or decelerate to the new velocity using the acceleration or deceleration of the
path interpolation command.

This function may be called multiple times. Each time this function is called, the new velocity is calculated as the original profile velocity of the path interpolation multiplied by the specified velocity multiplier.

All other profile parameters, including the starting velocity and end velocity, are not changed by this function (except as noted below). The target positions of the path interpolation are not changed.

If a different profile is specified for each segment of the path, the velocities of all profiles are multiplied by the specified multiplier. The end velocities of all profiles are also multiplied by the specified multiplier, except for the
end velocity of the final segment of the path.

The velocity multiplier must be between 0 and 2 inclusive. For example, to set the velocity to 50% of the original profile velocity, pass 0.5 to the multiplier argument. If 1 is passed to the multiplier argument, the velocity will be set
equal to the original profile velocity of the path interpolation.

If 0 is passed to the multiplier argument, the path interpolation will be paused as if the Pause function is called. The path interpolation can be resumed by calling this function again with a nonzero multiplier (the path interpolation can
also be resumed by calling the Resume function, in which case the motion will be resumed using the multiplier immediately before it was paused).

This function can also be used in place of the Resume function to resume a path interpolation that has been paused with the Pause function.

If the velocity after applying the multiplier is below 1 user unit per second, the new velocity will be set to 1 user unit per second.

Either of the two axes executing path interpolation can be passed to the axis argument. This operation of this function will be the same regardless of which of the axes is specified.

When this function is called, the profile of the path interpolation will be recalculated. The standard behavior of overrides apply (see Acceleration Reset ).

If the specified axis is not executing a path interpolation command started with StartPathIntplPos or StartPathIntplMov , this function will return an error.
