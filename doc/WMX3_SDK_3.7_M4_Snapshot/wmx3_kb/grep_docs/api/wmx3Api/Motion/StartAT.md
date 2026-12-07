# wmx3Api::Motion::StartAT

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::StartAT
- StartAT
- wmx3Api::Motion
- wmx3Api::Motion::StartAT (ATCommand *pATCommand, unsigned int numAddlCommands = 0, ATAdditionalCommand *pATAddlCommand = NULL) "WMX3APIFUNC StartAT(ATCommand *pATCommand, unsigned int numAddlCommands = 0, ATAdditionalCommand
  *pATAddlCommand = NULL);"
- Motion

## Signatures

```cpp
WMX3APIFUNC StartAT ( ATCommand * pATCommand , unsigned int numAddlCommands = 0 , ATAdditionalCommand * pATAddlCommand = NULL )
```

```cpp
WMX3APIFUNC StartAT ( ATCommand * pATCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , ATAdditionalCommand * pATAddlCommand = NULL )
```

```cpp
WMX3APIFUNC StartAT ( ATCommand * pATCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , ATAdditionalCommand * pATAddlCommand = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC StartAT ( ATCommand * pATCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , ATAdditionalCommand * pATAddlCommand = NULL )
```

Source: classwmx3_api_1_1_motion.html#aa59046a355cd2ea78953d8356c9e794a

Start executing a triggered AT motion command.

Parameters [in] pATCommand A pointer to a ATCommand that contains the AT parameters. [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPVTCommand . [in] pATAddlCommand An optional
argument that is a pointer to an array of ATAdditionalCommand objects. The size of the array should be equal to numAddlCommands . [in] pTrigger A pointer to an object of the Trigger class that specifies the trigger condition.

Remarks

An AT motion command consists of a sequence of acceleration-time points. The acceleration between two points is constant, and is equal to the acceleration of the latter point.

The AT command will start with the initial position equal to the current command position of the axis, the initial velocity equal to 0, and the initial time equal to 0. This initial point does not need to be specified (if the first point of
ATCommand has a timeMilliseconds of 0, that point is ignored).

The point times must be specified in ascending order. The point times do not need to be a multiple of the cycle time. The minimum number of points is 1 (with a time greater than 0).

This function will construct a rudimentary profile consisting of sequences of constant-acceleration segments. If the accelerations and times are not chosen carefully, the profile will end at a non-zero velocity.

This function allocates memory dynamically when called for the first time for the commanded axis after starting the WMX3 engine. See CreatePVTBuffer for additional information. See Function Calls related Memory Allocation for additional
information regarding dynamically allocated memory.

The numAddlCommands and pATAddlCommand optional arguments can be specified to append additional points to the AT command after the points defined in pATCommand . The pATAddlCommand argument is specified as a pointer to an array, and any
number of additional commands may be specified as long as the PVT memory buffer for the commanded axis (created with CreatePVTBuffer ) is large enough to hold all points that are defined in pATCommand and pATAddlCommand .

The motion will begin when the specified trigger condition is satisfied.

See also PVT Command , Trigger Motion

## Overload 2

```cpp
WMX3APIFUNC StartAT ( ATCommand * pATCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , ATAdditionalCommand * pATAddlCommand = NULL )
```

Source: classwmx3_api_1_1_motion.html#a3c757777b9b8fa80b7cff619638952d1

Start executing a triggered AT motion command with multiple trigger events.

Parameters [in] pATCommand A pointer to a ATCommand that contains the AT parameters. [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPVTCommand . [in] pATAddlCommand An optional
argument that is a pointer to an array of ATAdditionalCommand objects. The size of the array should be equal to numAddlCommands . [in] pTriggerEvents A pointer to an object of the TriggerEvents class that contains the trigger events.

Remarks

An AT motion command consists of a sequence of acceleration-time points. The acceleration between two points is constant, and is equal to the acceleration of the latter point.

The AT command will start with the initial position equal to the current command position of the axis, the initial velocity equal to 0, and the initial time equal to 0. This initial point does not need to be specified (if the first point of
ATCommand has a timeMilliseconds of 0, that point is ignored).

The point times must be specified in ascending order. The point times do not need to be a multiple of the cycle time. The minimum number of points is 1 (with a time greater than 0).

This function will construct a rudimentary profile consisting of sequences of constant-acceleration segments. If the accelerations and times are not chosen carefully, the profile will end at a non-zero velocity.

This function allocates memory dynamically when called for the first time for the commanded axis after starting the WMX3 engine. See CreatePVTBuffer for additional information. See Function Calls related Memory Allocation for additional
information regarding dynamically allocated memory.

The numAddlCommands and pATAddlCommand optional arguments can be specified to append additional points to the AT command after the points defined in pATCommand . The pATAddlCommand argument is specified as a pointer to an array, and any
number of additional commands may be specified as long as the PVT memory buffer for the commanded axis (created with CreatePVTBuffer ) is large enough to hold all points that are defined in pATCommand and pATAddlCommand .

The motion will begin when the specified multi-event trigger condition is satisfied.

See also PVT Command , Trigger Events

## Overload 3

```cpp
WMX3APIFUNC StartAT ( ATCommand * pATCommand , unsigned int numAddlCommands = 0 , ATAdditionalCommand * pATAddlCommand = NULL )
```

Source: classwmx3_api_1_1_motion.html#a5ceebc42e3c009b4ebac50c256ae76db

Start executing a AT motion command.

Parameters [in] pATCommand A pointer to a ATCommand that contains the AT parameters. [in] numAddlCommands An optional argument that specifies the number of additional commands to append after pPVTCommand . [in] pATAddlCommand An optional
argument that is a pointer to an array of ATAdditionalCommand objects. The size of the array should be equal to numAddlCommands .

Remarks

An AT motion command consists of a sequence of acceleration-time points. The acceleration between two points is constant, and is equal to the acceleration of the latter point.

The AT command will start with the initial position equal to the current command position of the axis, the initial velocity equal to 0, and the initial time equal to 0. This initial point does not need to be specified (if the first point of
ATCommand has a timeMilliseconds of 0, that point is ignored).

The point times must be specified in ascending order. The point times do not need to be a multiple of the cycle time. The minimum number of points is 1 (with a time greater than 0).

This function will construct a rudimentary profile consisting of sequences of constant-acceleration segments. If the accelerations and times are not chosen carefully, the profile will end at a non-zero velocity.

This function allocates memory dynamically when called for the first time for the commanded axis after starting the WMX3 engine. See CreatePVTBuffer for additional information. See Function Calls related Memory Allocation for additional
information regarding dynamically allocated memory.

The numAddlCommands and pATAddlCommand optional arguments can be specified to append additional points to the AT command after the points defined in pATCommand . The pATAddlCommand argument is specified as a pointer to an array, and any
number of additional commands may be specified as long as the PVT memory buffer for the commanded axis (created with CreatePVTBuffer ) is large enough to hold all points that are defined in pATCommand and pATAddlCommand .

See also PVT Command
