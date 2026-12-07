# wmx3Api::AdvVelocity::ResolveConstantLinearVel

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::AdvVelocity

Aliases:
- wmx3Api::AdvVelocity::ResolveConstantLinearVel
- ResolveConstantLinearVel
- WMX3APIFUNC ResolveConstantLinearVel(int axis);
- wmx3Api::AdvVelocity

## Signatures

```cpp
WMX3APIFUNC ResolveConstantLinearVel ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC ResolveConstantLinearVel ( int axis )
```

Source: classwmx3_api_1_1_adv_velocity.html#abbdf86870c2822b2e860a6bb1e4682c5

Resolve constant linear velocity control for an axis.

Parameters [in] axis The axis controlling the disc rotation (the slave axis specified for SetConstantLinearVel ).

Remarks

Resolves constant linear velocity control for an axis that was started with SetConstantLinearVel .

Upon resolving constant linear velocity control, the axis will continue to move at the velocity that the axis was moving at when this API function was called. To stop the axis, call the StartVel API function with a velocity of 0. Calling
the Stop API function instead will immediately change the command velocity of the axis to 0, as no deceleration is specified by SetConstantLinearVel .
