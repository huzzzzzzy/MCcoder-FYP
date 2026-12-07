# wmx3Api::ecApi::Ecat::StartAxisTQ

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::StartAxisTQ
- StartAxisTQ
- wmx3Api::ecApi::Ecat
- ECAPIFUNC StartAxisTQ(int slaveId, int axisIndex, short targetTrq)
- ECAPIFUNC StartAxisTQ(int masterId, int slaveId, int axisIndex, short targetTrq)
- ECAPIFUNC StartAxisTQ(int slaveId, int axisIndex, short targetTrq, unsigned int maxMotorSpeed)
- ECAPIFUNC StartAxisTQ(int masterId, int slaveId, int axisIndex, short targetTrq, unsigned int maxMotorSpeed)

## Signatures

```cpp
ECAPIFUNC StartAxisTQ ( int slaveId , int axisIndex , short targetTrq )
```

```cpp
ECAPIFUNC StartAxisTQ ( int masterId , int slaveId , int axisIndex , short targetTrq )
```

```cpp
ECAPIFUNC StartAxisTQ ( int slaveId , int axisIndex , short targetTrq , unsigned int maxMotorSpeed )
```

```cpp
ECAPIFUNC StartAxisTQ ( int masterId , int slaveId , int axisIndex , short targetTrq , unsigned int maxMotorSpeed )
```

## Overload 1

```cpp
ECAPIFUNC StartAxisTQ ( int masterId , int slaveId , int axisIndex , short targetTrq )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a94af947cbff3d7f82fc5ccefcb62f847

Start the TQ operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which TQ operation will be started. [in] axisIndex ID of axis for which TQ operation will be started. [in] targetTrq
Target torque.

## Overload 2

```cpp
ECAPIFUNC StartAxisTQ ( int masterId , int slaveId , int axisIndex , short targetTrq , unsigned int maxMotorSpeed )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad095e5c65e9e72af7af31e2cb7320753

Start the TQ operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which TQ operation will be started. [in] axisIndex ID of axis for which TQ operation will be started. [in] targetTrq
Target torque. [in] maxMotorSpeed Maximum motor speed.

## Overload 3

```cpp
ECAPIFUNC StartAxisTQ ( int slaveId , int axisIndex , short targetTrq )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a2b28f908f22435628a189eb4d77b04a0

Start the TQ operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which TQ operation will be started. [in] axisIndex ID of axis for which TQ operation will be started. [in] targetTrq Target torque.

## Overload 4

```cpp
ECAPIFUNC StartAxisTQ ( int slaveId , int axisIndex , short targetTrq , unsigned int maxMotorSpeed )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ad5ec3e987973087354936066d2a5320e

Start the TQ operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which TQ operation will be started. [in] axisIndex ID of axis for which TQ operation will be started. [in] targetTrq Target torque. [in] maxMotorSpeed Maximum motor speed.
