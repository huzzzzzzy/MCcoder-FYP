# wmx3Api::AdvMotion::SimulatePosAtTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SimulatePosAtTime
- SimulatePosAtTime
- wmx3Api::AdvMotion
- WMX3APIFUNC SimulatePosAtTime(SimulatePathIntplCommand *pPathIntplCommand, double timeMilliseconds, double *pPos1, double *pPos2, double *pMoveDistance, double *pRemainDistance, double *pTotalDistance);
- WMX3APIFUNC SimulatePosAtTime(SimulatePathIntpl3DCommand *pPathIntplCommand, double timeMilliseconds, double *pPos1, double *pPos2, double *pPos3, double *pMoveDistance, double *pRemainDistance, double *pTotalDistance);

## Signatures

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulatePathIntplCommand * pPathIntplCommand , double timeMilliseconds , double * pPos1 , double * pPos2 , double * pMoveDistance , double * pRemainDistance , double * pTotalDistance )
```

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulatePathIntpl3DCommand * pPathIntplCommand , double timeMilliseconds , double * pPos1 , double * pPos2 , double * pPos3 , double * pMoveDistance , double * pRemainDistance , double * pTotalDistance )
```

## Overload 1

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulatePathIntpl3DCommand * pPathIntplCommand , double timeMilliseconds , double * pPos1 , double * pPos2 , double * pPos3 , double * pMoveDistance , double * pRemainDistance , double * pTotalDistance )
```

Source: classwmx3_api_1_1_adv_motion.html#a45b2262f23b2c6da94863ebec670e4b7

Simulate a 3D path interpolation command without moving any axes. The move distance, remain distance, and total distance after the 3D path interpolation runs for a specified amount of time are returned.

Parameters [in] pPathIntplCommand A pointer to an object of the SimulatePathIntpl3DCommand class that contains the parameters for the 3D path interpolation. [in] timeMilliseconds The amount of time elapsed. This value is in units of
milliseconds. [out] pPos1 A pointer to a double type variable that will contain the position that the first axis is at after the specified amount of time elapses. [out] pPos2 A pointer to a double type variable that will contain the
position that the second axis is at after the specified amount of time elapses. [out] pPos3 A pointer to a double type variable that will contain the position that the third axis is at after the specified amount of time elapses. [out]
pMoveDistance A pointer to a double type variable that will contain the total distance moved along the three dimensional path. [out] pRemainDistance A pointer to a double type variable that will contain the total distance remaining in the
three dimensional path. [out] pTotalDistance A pointer to a double type variable that will contain the total distance along the entire three dimensional path. This value is always equal to the sum of the values returned by pMoveDistance and
pRemainDistance.

## Overload 2

```cpp
WMX3APIFUNC SimulatePosAtTime ( SimulatePathIntplCommand * pPathIntplCommand , double timeMilliseconds , double * pPos1 , double * pPos2 , double * pMoveDistance , double * pRemainDistance , double * pTotalDistance )
```

Source: classwmx3_api_1_1_adv_motion.html#aae20df0f4d04ddbdd7efa0d7020aa0f8

Simulate a path interpolation command without moving any axes. The move distance, remain distance, and total distance after the path interpolation runs for a specified amount of time are returned.

Parameters [in] pPathIntplCommand A pointer to an object of the SimulatePathIntplCommand class that contains the parameters for the path interpolation. [in] timeMilliseconds The amount of time elapsed. This value is in units of
milliseconds. [out] pPos1 A pointer to a double type variable that will contain the position that the first axis is at after the specified amount of time elapses. [out] pPos2 A pointer to a double type variable that will contain the
position that the second axis is at after the specified amount of time elapses. [out] pMoveDistance A pointer to a double type variable that will contain the total distance moved along the path in the two dimensional plane formed by the
first and second axes. [out] pRemainDistance A pointer to a double type variable that will contain the total distance remaining in the path in the two dimensional plane formed by the first and second axes. [out] pTotalDistance A pointer to
a double type variable that will contain the total distance along the entire path in the two dimensional plane formed by the first and second axes. This value is always equal to the sum of the values returned by pMoveDistance and
pRemainDistance.
