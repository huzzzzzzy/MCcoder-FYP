# wmx3Api::Motion::StartHelicalIntplPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartHelicalIntplPos
- StartHelicalIntplPos
- wmx3Api::Motion
- WMX3APIFUNC StartHelicalIntplPos(HelicalIntplCommand *pHelicalIntplCommand);
- Motion
- WMX3APIFUNC StartHelicalIntplPos(HelicalIntplCommand *pHelicalIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartHelicalIntplPos(HelicalIntplCommand *pHelicalIntplCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartHelicalIntplPos ( HelicalIntplCommand * pHelicalIntplCommand )
```

```cpp
WMX3APIFUNC StartHelicalIntplPos ( HelicalIntplCommand * pHelicalIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartHelicalIntplPos ( HelicalIntplCommand * pHelicalIntplCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartHelicalIntplPos ( HelicalIntplCommand * pHelicalIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#abe501d6c20f4881d5ed6f950cadc1198

Start a helical interpolation motion command. The helix is specified by the absolute center position of the helix, the rotation amount in degrees, and the end position of the linear axis.

Parameters [in] pHelicalIntplCommand A pointer to an object of the HelicalIntplCommand class that contains the interpolation parameters.

Remarks

This function moves three axes in a helical motion. The linear motion of the helix must be entirely along one axis, and the rotational motion of the helix must be entirely in the remaining two axes. The absolute center position of the
rotational motion, the rotation amount in degrees, and the absolute end position of the linear motion are specified.

The rotation amount can be greater than 360 degrees.

See also Helical Interpolation

## Overload 2

```cpp
WMX3APIFUNC StartHelicalIntplPos ( HelicalIntplCommand * pHelicalIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#a19a434b2058b58f8f0f13bde6f2a5c10

Start a triggered helical interpolation motion command. The helix is specified by the absolute center position of the helix, the rotation amount in degrees, and the absolute end position of the linear axis.

Parameters [in] pHelicalIntplCommand A pointer to an object of the HelicalIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This function is the same as the StartHelicalIntplPos function, except a trigger condition is specified. The motion will only begin when the specified trigger condition is satisfied.

See also Helical Interpolation , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartHelicalIntplPos ( HelicalIntplCommand * pHelicalIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#a0c44714d96a1f21460ebeab40d0f4fb1

Start a triggered helical interpolation motion command with multiple trigger events. The helix is specified by the absolute center position of the helix, the rotation amount in degrees, and the absolute end position of the linear axis.

Parameters [in] pHelicalIntplCommand A pointer to an object of the HelicalIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function is the same as the StartHelicalIntplPos function, except a multi-event trigger condition is specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Helical Interpolation , Trigger Events
