# wmx3Api::Motion::StartLinearIntplMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartLinearIntplMov
- StartLinearIntplMov
- wmx3Api::Motion
- WMX3APIFUNC StartLinearIntplMov(LinearIntplCommand *pLinearIntplCommand);
- Motion
- WMX3APIFUNC StartLinearIntplMov(LinearIntplCommand *pLinearIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartLinearIntplMov(LinearIntplCommand *pLinearIntplCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartLinearIntplMov ( LinearIntplCommand * pLinearIntplCommand )
```

```cpp
WMX3APIFUNC StartLinearIntplMov ( LinearIntplCommand * pLinearIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartLinearIntplMov ( LinearIntplCommand * pLinearIntplCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartLinearIntplMov ( LinearIntplCommand * pLinearIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#aedb8dd0e998609a3ae346e4ab191d128

Start a relative position linear interpolation motion command.

Parameters [in] pLinearIntplCommand A pointer to an object of the LinearIntplCommand class that contains the interpolation parameters.

Remarks

This function moves any number of axes to the specified relative target positions (relative to the command positions of the axes at the time that this function is executed). The motion is interpolated so that the axes move together in a
straight line.

See also Linear Interpolation

## Overload 2

```cpp
WMX3APIFUNC StartLinearIntplMov ( LinearIntplCommand * pLinearIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#ae7fdb7f42b500b8e11f4adef0d311a97

Start a relative position triggered linear interpolation motion command.

Parameters [in] pLinearIntplCommand A pointer to an object of the LinearIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This function moves any number of axes to the specified relative target positions (relative to the command positions of the axes at the time that this function is executed). The motion will only begin when the specified trigger condition is
satisfied. The motion is interpolated so that the axes move together in a straight line.

See also Linear Interpolation , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartLinearIntplMov ( LinearIntplCommand * pLinearIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#af1e7fac3731c8083f754e32967d8008c

Start a relative position triggered linear interpolation motion command with multiple trigger events.

Parameters [in] pLinearIntplCommand A pointer to an object of the LinearIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function moves any number of axes to the specified relative target positions (relative to the command positions of the axes at the time that this function is executed). The motion will only begin when the specified multi-event trigger
condition is satisfied. The motion is interpolated so that the axes move together in a straight line.

See also Linear Interpolation , Trigger Events
