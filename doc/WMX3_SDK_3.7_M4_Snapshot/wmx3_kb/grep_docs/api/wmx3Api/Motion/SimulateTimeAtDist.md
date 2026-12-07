# wmx3Api::Motion::SimulateTimeAtDist

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::SimulateTimeAtDist
- SimulateTimeAtDist
- WMX3APIFUNC SimulateTimeAtDist(SimulateLinearIntplCommand *pSimulateLinearIntplCommand, double specificDistance, double *pMoveTimeMilliseconds, double *pRemainTimeMilliseconds, double *pTotalTimeMilliseconds);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC SimulateTimeAtDist ( SimulateLinearIntplCommand * pSimulateLinearIntplCommand , double specificDistance , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

## Documentation

```cpp
WMX3APIFUNC SimulateTimeAtDist ( SimulateLinearIntplCommand * pSimulateLinearIntplCommand , double specificDistance , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

Source: classwmx3_api_1_1_motion.html#a906e1029593f426befb0b1771d266ecb

Simulate a linear interpolation motion command without moving any axes. The move time, remain time, and total time after the linear interpolation runs for a specified distance are returned.

Parameters [in] pSimulateLinearIntplCommand A pointer to a SimulateLinearIntplCommand that contains the simulated linear interpolation motion command parameters. [in] specificDistance The distance along the linear interpolation at which to
calculate the move time, remain time, and total time of the linear interpolation command. This is the distance in N dimensions, where N is the number of axes in the interpolation. [out] pMoveTimeMilliseconds A pointer to a double type
variable that will contain the amount of time elapsed when the axes travel a distance equal to specificDistance. The units are milliseconds. [out] pRemainTimeMilliseconds A pointer to a double type variable that will contain the amount of
time remaining when the axes travel a distance equal to specificDistance. The units are milliseconds. [out] pTotalTimeMilliseconds A pointer to a double type variable that will contain the total time that the linear interpolation takes to
complete. This value is always equal to the sum of the values returned by pMoveTime and pRemainTime. The units are milliseconds.
