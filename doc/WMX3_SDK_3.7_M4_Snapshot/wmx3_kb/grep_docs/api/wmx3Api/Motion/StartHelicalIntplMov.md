# wmx3Api::Motion::StartHelicalIntplMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartHelicalIntplMov
- StartHelicalIntplMov
- wmx3Api::Motion
- WMX3APIFUNC StartHelicalIntplMov(HelicalIntplCommand *pHelicalIntplCommand);
- Motion
- WMX3APIFUNC StartHelicalIntplMov(HelicalIntplCommand *pHelicalIntplCommand, Trigger *pTrigger);
- WMX3APIFUNC StartHelicalIntplMov(HelicalIntplCommand *pHelicalIntplCommand, TriggerEvents *pTriggerEvents);

## Signatures

```cpp
WMX3APIFUNC StartHelicalIntplMov ( HelicalIntplCommand * pHelicalIntplCommand )
```

```cpp
WMX3APIFUNC StartHelicalIntplMov ( HelicalIntplCommand * pHelicalIntplCommand , Trigger * pTrigger )
```

```cpp
WMX3APIFUNC StartHelicalIntplMov ( HelicalIntplCommand * pHelicalIntplCommand , TriggerEvents * pTriggerEvents )
```

## Overload 1

```cpp
WMX3APIFUNC StartHelicalIntplMov ( HelicalIntplCommand * pHelicalIntplCommand )
```

Source: classwmx3_api_1_1_motion.html#ae477791ce796689d78e3cc7664cb3beb

Start a helical interpolation motion command. The helix is specified by the relative center position of the helix, the rotation amount in degrees, and the relative end position of the linear axis.

Parameters [in] pHelicalIntplCommand A pointer to an object of the HelicalIntplCommand class that contains the interpolation parameters.

Remarks

This function moves three axes in a helical motion. The linear motion of the helix must be entirely along one axis, and the rotational motion of the helix must be entirely in the remaining two axes. The relative center position of the
rotational motion, the rotation amount in degrees, and the relative end position of the linear motion are specified.

The rotation amount can be greater than 360 degrees.

See also Helical Interpolation

## Overload 2

```cpp
WMX3APIFUNC StartHelicalIntplMov ( HelicalIntplCommand * pHelicalIntplCommand , Trigger * pTrigger )
```

Source: classwmx3_api_1_1_motion.html#ab6c29cfc4e403c67e1fde9efbf906beb

Start a triggered helical interpolation motion command. The helix is specified by the relative center position of the helix, the rotation amount in degrees, and the relative end position of the linear axis.

Parameters [in] pHelicalIntplCommand A pointer to an object of the HelicalIntplCommand class that contains the interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

This function is the same as the StartHelicalIntplMov function, except a trigger condition is specified. The motion will only begin when the specified trigger condition is satisfied.

See also Helical Interpolation , Trigger Motion

## Overload 3

```cpp
WMX3APIFUNC StartHelicalIntplMov ( HelicalIntplCommand * pHelicalIntplCommand , TriggerEvents * pTriggerEvents )
```

Source: classwmx3_api_1_1_motion.html#aec8de15a3e53c53035130ed5bf37b93d

Start a triggered helical interpolation motion command with multiple trigger events. The helix is specified by the relative center position of the helix, the rotation amount in degrees, and the relative end position of the linear axis.

Parameters [in] pHelicalIntplCommand A pointer to an object of the HelicalIntplCommand class that contains the interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

This function is the same as the StartHelicalIntplMov function, except a multi-event trigger condition is specified. The motion will only begin when the specified multi-event trigger condition is satisfied.

See also Helical Interpolation , Trigger Events
