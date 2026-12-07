# wmx3Api::Motion::SimulateLinearIntplPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::SimulateLinearIntplPos
- SimulateLinearIntplPos
- WMX3APIFUNC SimulateLinearIntplPos(SimulateLinearIntplCommand *pSimulateLinearIntplCommand,double *pPeakVelocity, double *pTotalTimeMilliseconds, double *pAccelerationTimeMilliseconds,double *pCruiseTimeMilliseconds, double
  *pDecelerationTimeMilliseconds);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC SimulateLinearIntplPos ( SimulateLinearIntplCommand * pSimulateLinearIntplCommand , double * pPeakVelocity , double * pTotalTimeMilliseconds , double * pAccelerationTimeMilliseconds , double * pCruiseTimeMilliseconds , double *
pDecelerationTimeMilliseconds )
```

## Documentation

```cpp
WMX3APIFUNC SimulateLinearIntplPos ( SimulateLinearIntplCommand * pSimulateLinearIntplCommand , double * pPeakVelocity , double * pTotalTimeMilliseconds , double * pAccelerationTimeMilliseconds , double * pCruiseTimeMilliseconds , double *
pDecelerationTimeMilliseconds )
```

Source: classwmx3_api_1_1_motion.html#a3820d8b76f9d22cb51df8738f7a7a977

Simulate a linear interpolation motion command without moving any axes. The peak velocity, acceleration time, cruise time (the time the axis velocity is constant), deceleration time, and total profile time of the linear interpolation motion
command are returned.

Parameters [in] pSimulateLinearIntplCommand A pointer to a SimulateLinearIntplCommand that contains the simulated linear interpolation motion command parameters. [out] pPeakVelocity A pointer to a double type variable that will contain the
highest composite velocity of the interpolating axes during the simulated motion command. This value is in user units per second. [out] pTotalTimeMilliseconds A pointer to an int type variable that will contain the total execution time of
the motion command. This value is in units of milliseconds. [out] pAccelerationTimeMilliseconds A pointer to an int variable that will contain the time that the axis spends accelerating during the motion command. This value is in units of
milliseconds. [out] pCruiseTimeMilliseconds A pointer to an int variable that will contain the time that the axis spends at the commanded velocity during the motion command. This value is in units of milliseconds. [out]
pDecelerationTimeMilliseconds A pointer to an int variable that will contain the time that the axis spends decelerating during the motion command. If the axis changes direction during the motion command, the deceleration time does not
include the time spent decelerating before changing direction. This value is in units of milliseconds.
