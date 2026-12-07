# wmx3Api::Home::SetCommandPosToFeedbackPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::SetCommandPosToFeedbackPos
- SetCommandPosToFeedbackPos
- WMX3APIFUNC SetCommandPosToFeedbackPos(int axis, double posChangePerCycle = 0);
- wmx3Api::Home
- Home

## Signatures

```cpp
WMX3APIFUNC SetCommandPosToFeedbackPos ( int axis , double posChangePerCycle = 0 )
```

## Documentation

```cpp
WMX3APIFUNC SetCommandPosToFeedbackPos ( int axis , double posChangePerCycle = 0 )
```

Source: classwmx3_api_1_1_home.html#a136b0b82ad2611a82469c49c20abcb3c

Set the current cyclic command position equal to the feedback position.

Parameters [in] axis The axis to set the command position to feedback position. [in] posChangePerCycle An optional argument that limits the rate at which this function causes the command position to change every cycle. If this value is set,
the command position will cchange by at most this number of user units every cycle.

Remarks

This function changes the current command position to be equal to the current feedback position. Unlike the SetCommandPos and SetFeedbackPos functions, the commanded position itself is changed and the home position is not shifted. Because
of this, the axis may move as a result of this function, although it typically will not because the command position is set to the feedback position.

If the posChangePerCycle optional argument is set, the rate at which this function causes the command position to change will be limited to that many user units per cycle. Thus, it sets a "velocity" for the change in command position, in
user units per cycle.

This function can be used to set the command position to be exactly at a physical boundary. A motion command can be executed to push the axis against a physical boundary (taking care that the output torque is small enough as to not damage
the machine). When the axis touches the physical boundary, the feedback position will stop changing even as the command position continues increasing (or decreasing) to positions beyond the boundary. After this point, this function can be
called to return the command position back to the position where the feedback position stopped changing, which is exactly at the physical boundary. The posChangePerCycle argument might be set to a nonzero value if the servo generates an
alarm from changing the position command too rapidly during this operation.
