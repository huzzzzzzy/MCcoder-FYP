# wmx3Api::Home::SetFeedbackPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Home
Manual version: 3.6u1

Aliases:
- wmx3Api::Home::SetFeedbackPos
- SetFeedbackPos
- WMX3APIFUNC SetFeedbackPos(int axis, double position);
- wmx3Api::Home
- Home

## Signatures

```cpp
WMX3APIFUNC SetFeedbackPos ( int axis , double position )
```

## Documentation

```cpp
WMX3APIFUNC SetFeedbackPos ( int axis , double position )
```

Source: classwmx3_api_1_1_home.html#a74b732cd6bbfb89ec483b24392fb1664

Set the current feedback position of the axis to the specified value.

Parameters [in] axis The axis to set the feedback position of. [in] position The value to set the axis feedback position to.

Remarks

This function will set the current feedback position of the specified axis to the specified value by shifting the home position. This axis will not move during this operation (the command sent to the servo will remain the same).

The specified axis must be in Idle state before calling this function. This function can be called for sync master axes or sync slave axes (in which case the axis will be in Sync instead of Idle ).

If the API Wait Until Motion Start parameter is enabled, this function will not return until after the next cycle, when the home position has been updated. Motion functions can be called after this function returns, and the target positions
will be calculated correctly based on the updated home position. If the API Wait Until Motion Start parameter is disabled, the user must wait until the next cycle and verify that the home position has been updated using the GetStatus
function before calling motion functions. See Function Calls to blocking for additional information.

See also Tutorial 4-2: Set coordinates
