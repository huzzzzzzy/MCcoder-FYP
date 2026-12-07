# wmx3Api::AdvMotion::StartPathIntpl3DMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::StartPathIntpl3DMov
- StartPathIntpl3DMov
- wmx3Api::AdvMotion
- wmx3Api::AdvMotion::StartPathIntpl3DMov (PathIntpl3DCommand *pPathIntplCommand, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL) "WMX3APIFUNC StartPathIntpl3DMov(PathIntpl3DCommand
  *pPathIntplCommand, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL);"
- wmx3Api::AdvMotion::StartPathIntpl3DMov (PathIntpl3DCommand *pPathIntplCommand, Trigger *pTrigger, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL) "WMX3APIFUNC
  StartPathIntpl3DMov(PathIntpl3DCommand *pPathIntplCommand, Trigger *pTrigger, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL);"
- wmx3Api::AdvMotion::StartPathIntpl3DMov (PathIntpl3DCommand *pPathIntplCommand, TriggerEvents *pTriggerEvents, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL) "WMX3APIFUNC
  StartPathIntpl3DMov(PathIntpl3DCommand *pPathIntplCommand, TriggerEvents *pTriggerEvents, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL);"

## Signatures

```cpp
WMX3APIFUNC StartPathIntpl3DMov ( PathIntpl3DCommand * pPathIntplCommand , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

```cpp
WMX3APIFUNC StartPathIntpl3DMov ( PathIntpl3DCommand * pPathIntplCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

```cpp
WMX3APIFUNC StartPathIntpl3DMov ( PathIntpl3DCommand * pPathIntplCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC StartPathIntpl3DMov ( PathIntpl3DCommand * pPathIntplCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

Source: classwmx3_api_1_1_adv_motion.html#af139317868cf38fa9b6abb907c3a7fa5

Start a relative position triggered 3D path interpolation motion. This motion command combines line interpolation and circular interpolation in one path.

Parameters [in] pPathIntplCommand A pointer to a PathIntplCommand that contains the path interpolation parameters. [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger condition. [in] numAddlCommands An
optional argument that specifies the number of additional commands to append after pPathIntplCommand . [in] pPathIntplAddlCommand An optional argument that is a pointer to an array of PathIntpl3DAdditionalCommand objects. The size of the
array should be equal to numAddlCommands .

Remarks

This function starts a path interpolation motion with a trigger condition. The motion will only begin when the specified trigger condition is satisfied. All positions are specified as relative positions (relative to the command positions at
the time that this function is executed).

This function allocates memory dynamically when called for the first time for the first interpolating axis (axis[0]) after starting the WMX3 engine. See CreatePathIntplBuffer for additional information. See Function Calls related Memory
Allocation for additional information regarding dynamically allocated memory.

The numAddlCommands and pPathIntplAddlCommand optional arguments can be specified to append additional segments to the path interpolation command after the segments defined in pPathIntplCommand . The pPathIntplAddlCommand argument is
specified as a pointer to an array, and any number of additional commands may be specified as long as the path interpolation memory buffer for the commanded axis (created with CreatePathIntplBuffer ) is large enough to hold all segments
that are defined in pPathIntplCommand and pPathIntplAddlCommand .

See also 3D Path Interpolation , Trigger Motion

## Overload 2

```cpp
WMX3APIFUNC StartPathIntpl3DMov ( PathIntpl3DCommand * pPathIntplCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

Source: classwmx3_api_1_1_adv_motion.html#a28a300079217ee4ab25017cf36cd14f3

Start a relative position triggered 3D path interpolation motion command with multiple trigger events. This motion combines line interpolation and circular interpolation in one path.

Parameters [in] pPathIntplCommand A pointer to a PathIntplCommand that contains the path interpolation parameters. [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events. [in] numAddlCommands
An optional argument that specifies the number of additional commands to append after pPathIntplCommand . [in] pPathIntplAddlCommand An optional argument that is a pointer to an array of PathIntpl3DAdditionalCommand objects. The size of the
array should be equal to numAddlCommands .

Remarks

This function starts a path interpolation motion with a multi-event trigger condition. The motion will only begin when the specified multi-event trigger condition is satisfied. All positions are specified as relative positions (relative to
the command positions at the time that this function is executed).

This function allocates memory dynamically when called for the first time for the first interpolating axis (axis[0]) after starting the WMX3 engine. See CreatePathIntplBuffer for additional information. See Function Calls related Memory
Allocation for additional information regarding dynamically allocated memory.

The numAddlCommands and pPathIntplAddlCommand optional arguments can be specified to append additional segments to the path interpolation command after the segments defined in pPathIntplCommand . The pPathIntplAddlCommand argument is
specified as a pointer to an array, and any number of additional commands may be specified as long as the path interpolation memory buffer for the commanded axis (created with CreatePathIntplBuffer ) is large enough to hold all segments
that are defined in pPathIntplCommand and pPathIntplAddlCommand .

See also 3D Path Interpolation , Trigger Events

## Overload 3

```cpp
WMX3APIFUNC StartPathIntpl3DMov ( PathIntpl3DCommand * pPathIntplCommand , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

Source: classwmx3_api_1_1_adv_motion.html#a470b5a405968943345e2668c6023bed6

Start a relative position 3D path interpolation motion. This motion command combines line interpolation and circular interpolation in one path.

Parameters [in] pPathIntplCommand A pointer to a PathIntplCommand that contains the path interpolation parameters. All positions are specified as relative positions (relative to the command positions at the time that this function is
executed). [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPathIntplCommand . [in] pPathIntplAddlCommand An optional argument that is a pointer to an array of
PathIntpl3DAdditionalCommand objects. The size of the array should be equal to numAddlCommands .

Remarks

This function allocates memory dynamically when called for the first time for the first interpolating axis (axis[0]) after starting the WMX3 engine. See CreatePathIntplBuffer for additional information. See Function Calls related Memory
Allocation for additional information regarding dynamically allocated memory.

The numAddlCommands and pPathIntplAddlCommand optional arguments can be specified to append additional segments to the path interpolation command after the segments defined in pPathIntplCommand . The pPathIntplAddlCommand argument is
specified as a pointer to an array, and any number of additional commands may be specified as long as the path interpolation memory buffer for the commanded axis (created with CreatePathIntplBuffer ) is large enough to hold all segments
that are defined in pPathIntplCommand and pPathIntplAddlCommand .

See also 3D Path Interpolation
