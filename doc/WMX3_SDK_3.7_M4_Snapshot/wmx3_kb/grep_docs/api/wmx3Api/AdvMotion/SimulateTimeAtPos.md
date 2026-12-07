# wmx3Api::AdvMotion::SimulateTimeAtPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SimulateTimeAtPos
- SimulateTimeAtPos
- wmx3Api::AdvMotion
- WMX3APIFUNC SimulateTimeAtPos(SimulatePathIntplCommand *pPathIntplCommand, double specificPos1, double specificPos2, unsigned int minimumSearchIndex, double *pMoveTimeMilliseconds, double *pRemainTimeMilliseconds,double
  *pTotalTimeMilliseconds);
- WMX3APIFUNC SimulateTimeAtPos(SimulatePathIntpl3DCommand *pPathIntplCommand, double specificPos1, double specificPos2, double specificPos3, unsigned int minimumSearchIndex, double *pMoveTimeMilliseconds, double
  *pRemainTimeMilliseconds,double *pTotalTimeMilliseconds);

## Signatures

```cpp
WMX3APIFUNC SimulateTimeAtPos ( SimulatePathIntplCommand * pPathIntplCommand , double specificPos1 , double specificPos2 , unsigned int minimumSearchIndex , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double *
pTotalTimeMilliseconds )
```

```cpp
WMX3APIFUNC SimulateTimeAtPos ( SimulatePathIntpl3DCommand * pPathIntplCommand , double specificPos1 , double specificPos2 , double specificPos3 , unsigned int minimumSearchIndex , double * pMoveTimeMilliseconds , double *
pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

## Overload 1

```cpp
WMX3APIFUNC SimulateTimeAtPos ( SimulatePathIntpl3DCommand * pPathIntplCommand , double specificPos1 , double specificPos2 , double specificPos3 , unsigned int minimumSearchIndex , double * pMoveTimeMilliseconds , double *
pRemainTimeMilliseconds , double * pTotalTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#a85bc179c0e95cc6d8f6df33d9940d2f4

Simulate a 3D path interpolation command without moving any axes. The elapsed time and remaining time after the axis reaches the specified position are returned.

Parameters [in] pPathIntplCommand A pointer to an object of the SimulatePathIntpl3DCommand class that contains the parameters for the 3D path interpolation. [in] specificPos1 The position of the first axis at which to calculate the move
time, remain time, and total time of the 3D path interpolation command. [in] specificPos2 The position of the second axis at which to calculate the move time, remain time, and total time of the 3D path interpolation command. [in]
specificPos3 The position of the third axis at which to calculate the move time, remain time, and total time of the 3D path interpolation command. [in] minimumSearchIndex The minimum index of the interpolation segments defined in
pPathIntplCommand at which to search for the specified positions. [out] pMoveTimeMilliseconds A pointer to a double type variable that will contain the amount of time elapsed when the axes reach the position in three dimensions specified by
specificPos1, specificPos2, and specificPos3. The units are milliseconds. [out] pRemainTimeMilliseconds A pointer to a double type variable that will contain the amount of time remaining in the 3D path interpolation when the axes reach the
position in three dimensions specified by specificPos1, specificPos2, and specificPos3. The units are milliseconds. [out] pTotalTimeMilliseconds A pointer to a double type variable that will contain the total time of the 3D path
interpolation. This value is always equal to the sum of the values returned by pMoveTime and pRemainTime. The units are milliseconds.

Remarks

This function simulates a 3D path interpolation command, and calculates the time at which the axes reach a particular position during the 3D path interpolation. If the axes do not pass the specified position during the entire 3D path
interpolation, this function will return an error. The specified position must be within 1 user unit of the path for this function to consider the interpolating axes to have crossed the position.

By setting the minimumSearchIndex value appropriately, simulations can be performed for path interpolations in which the path crosses the specified position multiple times.

For example, if the path crosses the specified position during the interpolation segments at indices 0, 2, and 4:

minimumSearchIndex = 0 will cause the simulation to calculate the move time, remain time, and total time for the first time that the path crosses the specified position.

minimumSearchIndex = 1 or 2 will cause the simulation to calculate the move time, remain time, and total time for the second time that the path crosses the specified position.

minimumSearchIndex = 3 or 4 will cause the simulation to calculate the move time, remain time, and total time for the third time that the path crosses the specified position.

## Overload 2

```cpp
WMX3APIFUNC SimulateTimeAtPos ( SimulatePathIntplCommand * pPathIntplCommand , double specificPos1 , double specificPos2 , unsigned int minimumSearchIndex , double * pMoveTimeMilliseconds , double * pRemainTimeMilliseconds , double *
pTotalTimeMilliseconds )
```

Source: classwmx3_api_1_1_adv_motion.html#ad7928f2457c807f4397ea065ee1e1072

Simulate a path interpolation command without moving any axes. The elapsed time and remaining time after the axis reaches the specified position are returned.

Parameters [in] pPathIntplCommand A pointer to an object of the SimulatePathIntplCommand class that contains the parameters for the path interpolation. [in] specificPos1 The position of the first axis at which to calculate the move time,
remain time, and total time of the path interpolation command. [in] specificPos2 The position of the second axis at which to calculate the move time, remain time, and total time of the path interpolation command. [in] minimumSearchIndex The
minimum index of the interpolation segments defined in pPathIntplCommand at which to search for the specified positions. [out] pMoveTimeMilliseconds A pointer to a double type variable that will contain the amount of time elapsed when the
axes reach the position of specificPos1 and specificPos2. The units are milliseconds. [out] pRemainTimeMilliseconds A pointer to a double type variable that will contain the amount of time remaining in the path interpolation when the axes
reach the position of specificPos1 and specificPos2. The units are milliseconds. [out] pTotalTimeMilliseconds A pointer to a double type variable that will contain the total time of the path interpolation. This value is always equal to the
sum of the values returned by pMoveTime and pRemainTime. The units are milliseconds.

Remarks

This function simulates a path interpolation command, and calculates the time at which the axes reach a particular position during the path interpolation. If the axes do not pass the specified position during the entire path interpolation,
this function will return an error. The specified position must be within 1 user unit of the path for this function to consider the interpolating axes to have crossed the position.

By setting the minimumSearchIndex value appropriately, simulations can be performed for path interpolations in which the path crosses the specified position multiple times.

For example, if the path crosses the specified position during the interpolation segments at indices 0, 2, and 4:

minimumSearchIndex = 0 will cause the simulation to calculate the move time, remain time, and total time for the first time that the path crosses the specified position.

minimumSearchIndex = 1 or 2 will cause the simulation to calculate the move time, remain time, and total time for the second time that the path crosses the specified position.

minimumSearchIndex = 3 or 4 will cause the simulation to calculate the move time, remain time, and total time for the third time that the path crosses the specified position.
