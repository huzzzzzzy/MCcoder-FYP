# wmx3Api::AdvMotion::SimulateTimeAtDist

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SimulateTimeAtDist
- SimulateTimeAtDist
- wmx3Api::AdvMotion
- WMX3APIFUNC SimulateTimeAtDist(SimulatePathIntplCommand *pPathIntplCommand, double specificDistance, double *pMoveTimeMilliseconds, double *pRemainTimeMilliseconds, double *pTotalTimeMilliseconds);
- WMX3APIFUNC SimulateTimeAtDist(SimulatePathIntpl3DCommand *pPathIntplCommand, double specificDistance, double *pMoveTimeMilliseconds, double *pRemainTimeMilliseconds, double *pTotalTimeMilliseconds);

## Signatures

```cpp
WMX3APIFUNC SimulateTimeAtDist ( SimulatePathIntplCommand * pPathIntplCommand , double specificDistance , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

```cpp
WMX3APIFUNC SimulateTimeAtDist ( SimulatePathIntpl3DCommand * pPathIntplCommand , double specificDistance , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

## Overload 1

```cpp
WMX3APIFUNC SimulateTimeAtDist ( SimulatePathIntpl3DCommand * pPathIntplCommand , double specificDistance , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#aba23f52791e1972449683fd9acddee31

Simulate a 3D path interpolation command without moving any axes. The move time, remain time, and total time after the 3D path interpolation runs for the specified distance are returned.

Parameters [in] pPathIntplCommand A pointer to an object of the SimulatePathIntpl3DCommand class that contains the parameters for the 3D path interpolation. [in] specificDistance The distance along the path at which to calculate the move
time, remain time, and total time of the 3D path interpolation command. [out] pMoveTimeMilliseconds A pointer to a double type variable that will contain the amount of time elapsed when the axes travel along the path a distance equal to
specificDistance. The units are milliseconds. [out] pRemainTimeMilliseconds A pointer to a double type variable that will contain the amount of time remaining in the 3D path interpolation when the axes travel along the path a distance equal
to specificDistance. The units are milliseconds. [out] pTotalTimeMilliseconds A pointer to a double type variable that will contain the total time of the 3D path interpolation. This value is always equal to the sum of the values returned by
pMoveTime and pRemainTime. The units are milliseconds.

## Overload 2

```cpp
WMX3APIFUNC SimulateTimeAtDist ( SimulatePathIntplCommand * pPathIntplCommand , double specificDistance , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#a07ba378b64e3fae5c1c6c5d56cd8f2aa

Simulate a path interpolation command without moving any axes. The move time, remain time, and total time after the path interpolation runs for the specified distance are returned.

Parameters [in] pPathIntplCommand A pointer to an object of the SimulatePathIntplCommand class that contains the parameters for the path interpolation. [in] specificDistance The distance along the path at which to calculate the move time,
remain time, and total time of the path interpolation command. [out] pMoveTimeMilliseconds A pointer to a double type variable that will contain the amount of time elapsed when the axes travel along the path a distance equal to
specificDistance. The units are milliseconds. [out] pRemainTimeMilliseconds A pointer to a double type variable that will contain the amount of time remaining in the path interpolation when the axes travel along the path a distance equal to
specificDistance. The units are milliseconds. [out] pTotalTimeMilliseconds A pointer to a double type variable that will contain the total time of the path interpolation. This value is always equal to the sum of the values returned by
pMoveTime and pRemainTime. The units are milliseconds.
