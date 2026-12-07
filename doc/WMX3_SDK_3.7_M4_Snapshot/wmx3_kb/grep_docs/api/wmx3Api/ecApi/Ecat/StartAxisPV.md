# wmx3Api::ecApi::Ecat::StartAxisPV

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::StartAxisPV
- StartAxisPV
- wmx3Api::ecApi::Ecat
- ECAPIFUNC StartAxisPV(int slaveId, int axisIndex, int targetVel, unsigned int profileAcc, unsigned int profileDec)
- ECAPIFUNC StartAxisPV(int masterId, int slaveId, int axisIndex, int targetVel, unsigned int profileAcc, unsigned int profileDec)
- ECAPIFUNC StartAxisPV(int slaveId, int axisIndex, int targetVel, unsigned int profileAcc, unsigned int profileDec, unsigned short maxTorque)
- ECAPIFUNC StartAxisPV(int masterId, int slaveId, int axisIndex, int targetVel, unsigned int profileAcc, unsigned int profileDec, unsigned short maxTorque)

## Signatures

```cpp
ECAPIFUNC StartAxisPV ( int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec )
```

```cpp
ECAPIFUNC StartAxisPV ( int masterId , int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec )
```

```cpp
ECAPIFUNC StartAxisPV ( int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec , unsigned short maxTorque )
```

```cpp
ECAPIFUNC StartAxisPV ( int masterId , int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec , unsigned short maxTorque )
```

## Overload 1

```cpp
ECAPIFUNC StartAxisPV ( int masterId , int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad3c6553305e1af07f03c6a41f59702b3

Start the PV operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which PV operation will be started. [in] axisIndex ID of axis for which PV operation will be started. [in] targetVel
Target velocity. [in] profileAcc Profile acceleration. [in] profileDec Profile deceleration.

## Overload 2

```cpp
ECAPIFUNC StartAxisPV ( int masterId , int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec , unsigned short maxTorque )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a374991497281c06d1f3928f3bf5ae4e7

Start the PV operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which PV operation will be started. [in] axisIndex ID of axis for which PV operation will be started. [in] targetVel
Target velocity. [in] profileAcc Profile acceleration. [in] profileDec Profile deceleration. [in] maxTorque Maximum torque.

## Overload 3

```cpp
ECAPIFUNC StartAxisPV ( int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac0959a7ff8044835ca808938fff56de4

Start the PV operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which PV operation will be started. [in] axisIndex ID of axis for which PV operation will be started. [in] targetVel Target velocity. [in] profileAcc Profile acceleration. [in]
profileDec Profile deceleration.

## Overload 4

```cpp
ECAPIFUNC StartAxisPV ( int slaveId , int axisIndex , int targetVel , unsigned int profileAcc , unsigned int profileDec , unsigned short maxTorque )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a42e5e76148a6256a6773bd0cbec15dc8

Start the PV operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which PV operation will be started. [in] axisIndex ID of axis for which PV operation will be started. [in] targetVel Target velocity. [in] profileAcc Profile acceleration. [in]
profileDec Profile deceleration. [in] maxTorque Maximum torque.
