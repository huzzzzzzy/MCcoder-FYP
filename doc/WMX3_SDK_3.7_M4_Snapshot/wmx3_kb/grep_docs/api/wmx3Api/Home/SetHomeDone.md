# wmx3Api::Home::SetHomeDone

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::SetHomeDone
- SetHomeDone
- WMX3APIFUNC SetHomeDone(int axis, unsigned char value);
- wmx3Api::Home
- Home

## Signatures

```cpp
WMX3APIFUNC SetHomeDone ( int axis , unsigned char value )
```

## Documentation

```cpp
WMX3APIFUNC SetHomeDone ( int axis , unsigned char value )
```

Source: classwmx3_api_1_1_home.html#a16d4f13d18b19ed730fa93d2d8d60911

Set the "home done" state.

Parameters [in] axis The axis to set the "home done" state. [in] value Specify 0 to set the "home done" state to FALSE or 1 to set the "home done" state to TRUE.

Remarks

This function sets the Home Done state of each axis. This state can be obtained by reading the Home Done member of the CoreMotionAxisStatus structure returned by the GetStatus API function.

The Home Done state of the axis is automatically set to TRUE after a successful homing operation. Depending on the Clear Home Done On Servo Off and Clear Home Done On Comm Stop parameters, the Home Done state may be set to FALSE when
communication is stopped or the axis servo is turned off.

This function can be used to manually override the Home Done state that is normally set or reset as described above. This may be useful if the user implements a custom homing routine.

The Home Done state affects several operations. The software limit (set with Soft Limit Type parameter) only triggers while the Home Done state is TRUE.
