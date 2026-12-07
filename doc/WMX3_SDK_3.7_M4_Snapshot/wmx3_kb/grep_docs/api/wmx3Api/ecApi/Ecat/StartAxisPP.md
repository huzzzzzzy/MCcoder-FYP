# wmx3Api::ecApi::Ecat::StartAxisPP

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::StartAxisPP
- StartAxisPP
- wmx3Api::ecApi::Ecat
- ECAPIFUNC StartAxisPP(int slaveId, int axisIndex, int targetPos, unsigned int profileVel, unsigned int profileAcc, unsigned int profileDec, char immediately = -1, char relative = -1)
- ECAPIFUNC StartAxisPP(int masterId, int slaveId, int axisIndex, int targetPos, unsigned int profileVel, unsigned int profileAcc, unsigned int profileDec, char immediately = -1, char relative = -1)

## Signatures

```cpp
ECAPIFUNC StartAxisPP ( int slaveId , int axisIndex , int targetPos , unsigned int profileVel , unsigned int profileAcc , unsigned int profileDec , char immediately = -1 , char relative = -1 )
```

```cpp
ECAPIFUNC StartAxisPP ( int masterId , int slaveId , int axisIndex , int targetPos , unsigned int profileVel , unsigned int profileAcc , unsigned int profileDec , char immediately = -1 , char relative = -1 )
```

## Overload 1

```cpp
ECAPIFUNC StartAxisPP ( int masterId , int slaveId , int axisIndex , int targetPos , unsigned int profileVel , unsigned int profileAcc , unsigned int profileDec , char immediately = -1 , char relative = -1 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa23a03089ada93acd2d9c831ff604981

Start the PP operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which PP operation will be started. [in] axisIndex ID of axis for which PP operation will be started. [in] targetPos
Target position. [in] profileVel Profile velocity. [in] profileAcc Profile acceleration. [in] profileDec Profile deceleration. [in] immediately Start profile immediately. If -1, use previous setting. If 0, start profile after previous
profile motion end. If 1, start profile immediately which will override previous profile motion. [in] relative Position specified by targetPos is a relative motion. If -1, use previous setting. If 0, position specified by targetPos is an
absolute position. If 1, position specified by targetPos is a relative motion.

## Overload 2

```cpp
ECAPIFUNC StartAxisPP ( int slaveId , int axisIndex , int targetPos , unsigned int profileVel , unsigned int profileAcc , unsigned int profileDec , char immediately = -1 , char relative = -1 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1f9b89fa8df011ff33164eb92c8d6b06

Start the PP operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which PP operation will be started. [in] axisIndex ID of axis for which PP operation will be started. [in] targetPos Target position. [in] profileVel Profile velocity. [in]
profileAcc Profile acceleration. [in] profileDec Profile deceleration. [in] immediately Start profile immediately. If -1, use previous setting. If 0, start profile after previous profile motion end. If 1, start profile immediately which
will override previous profile motion. [in] relative Position specified by targetPos is a relative motion. If -1, use previous setting. If 0, position specified by targetPos is an absolute position. If 1, position specified by targetPos is
a relative motion.
