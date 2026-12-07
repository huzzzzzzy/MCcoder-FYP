# wmx3Api::Motion::SimulateTimeAtPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::SimulateTimeAtPos
- SimulateTimeAtPos
- WMX3APIFUNC SimulateTimeAtPos(SimulatePosCommand *pSimulatePosCommand, double specificPos, double *pMoveTimeMilliseconds, double *pRemainTimeMilliseconds);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC SimulateTimeAtPos ( SimulatePosCommand * pSimulatePosCommand , double specificPos , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds )
```

## Documentation

```cpp
WMX3APIFUNC SimulateTimeAtPos ( SimulatePosCommand * pSimulatePosCommand , double specificPos , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds )
```

Source: classwmx3_api_1_1_motion.html#a911968670894d7d7a7695ff95317e8cb

Simulate a position command without moving any axes. The elapsed time and remaining time after the axis reaches the specified position are returned.

Parameters [in] pSimulatePosCommand A pointer to a SimulatePosCommand that contains the simulated position command parameters. [in] specificPos The position at which to calculate the "move time" and "remain time" of the profile. This value
is in user units. [out] pMoveTimeMilliseconds A pointer to an double type variable that will contain the amount of time elapsed when the axis first reaches the "specific position." This value is in units of milliseconds. [out]
pRemainTimeMilliseconds A pointer to an double type variable that will contain the amount of time remaining in the motion command when the axis reaches the "specific position." This value is in units of milliseconds.
