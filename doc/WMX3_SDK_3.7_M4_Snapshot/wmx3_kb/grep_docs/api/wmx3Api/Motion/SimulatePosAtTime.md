# wmx3Api::Motion::SimulatePosAtTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::SimulatePosAtTime
- SimulatePosAtTime
- wmx3Api::Motion
- WMX3APIFUNC SimulatePosAtTime(SimulatePosCommand *pSimulatePosCommand, int returnType,double timeMilliseconds, double *pCalculatedPos, double *pCalculatedVel);
- Motion
- WMX3APIFUNC SimulatePosAtTime(SimulateLinearIntplCommand *pSimulateLinearIntplCommand, double timeMilliseconds, double *pPosArray, double *pMoveDistance, double *pRemainDistance, double *pTotalDistance);

## Signatures

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulatePosCommand * pSimulatePosCommand , int returnType , double timeMilliseconds , double * pCalculatedPos , double * pCalculatedVel )
```

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulateLinearIntplCommand * pSimulateLinearIntplCommand , double timeMilliseconds , double * pPosArray , double * pMoveDistance , double * pRemainDistance , double * pTotalDistance )
```

## Overload 1

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulateLinearIntplCommand * pSimulateLinearIntplCommand , double timeMilliseconds , double * pPosArray , double * pMoveDistance , double * pRemainDistance , double * pTotalDistance )
```

Source: classwmx3_api_1_1_motion.html#a32591aa5a255533859f96f5c91550ce2

Simulate a linear interpolation motion command without moving any axes. The move distance, remain distance, and total distance after the linear interpolation runs for a specified amount of time are returned.

Parameters [in] pSimulateLinearIntplCommand A pointer to a SimulateLinearIntplCommand that contains the simulated linear interpolation motion command parameters. [in] timeMilliseconds The amount of time elapsed. This value is in units of
milliseconds. [out] pPosArray A pointer to a double type array that will contains the positions of the interpolated axes after the specified amount of time elapses. The size of the array must be equal to or greater than the axisCount of
pSimulateLinearIntplCommand->linearIntplCommand. [out] pMoveDistance A pointer to a double type variable that will contain the total distance moved along the linear interpolation after the specified time elapses. [out] pRemainDistance A
pointer to a double type variable that will contain the total distance remaining in the linear interpolation after the specified time elapses. [out] pTotalDistance A pointer to a double type variable that will contain the total distance
along the entire linear interpolation. This value is always equal to the sum of the values returned by pMoveDistance and pRemainDistance.

## Overload 2

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulatePosCommand * pSimulatePosCommand , int returnType , double timeMilliseconds , double * pCalculatedPos , double * pCalculatedVel )
```

Source: classwmx3_api_1_1_motion.html#a9f9f6161638bede669305bd2207d0afb

Simulate a position command without moving any axes. The position and velocity of the axis after the motion command runs for the specified time are returned.

Parameters [in] pSimulatePosCommand A pointer to a SimulatePosCommand that contains the simulated position command parameters. [in] returnType Determines whether the value specified for the "timeMilliseconds" argument represents the time
elapsed or the time remaining. If 0, the "timeMilliseconds" specified is the time elapsed. If 1, the "timeMilliseconds" specified is the time remaining. [in] timeMilliseconds The amount of time elapsed or remaining, depending on the value
specified for the "returnType" function argument. This value is in units of milliseconds. [out] pCalculatedPos A pointer to a double type variable that will contain the position that the axis is at after the specified amount of time elapses
or remains. This value is in user units. [out] pCalculatedVel A pointer to a double type variable that will contain the velocity that the axis is at after the specified amount of time elapses or remains. This value is in user units per
second.
