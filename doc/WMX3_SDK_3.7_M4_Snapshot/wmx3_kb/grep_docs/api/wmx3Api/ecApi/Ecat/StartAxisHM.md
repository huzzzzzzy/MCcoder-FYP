# wmx3Api::ecApi::Ecat::StartAxisHM

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::StartAxisHM
- StartAxisHM
- wmx3Api::ecApi::Ecat
- ECAPIFUNC StartAxisHM(int slaveId, int axisIndex, int method, unsigned int switchSpeed, unsigned int zeroSpeed, unsigned int hmAcc)
- ECAPIFUNC StartAxisHM(int masterId, int slaveId, int axisIndex, int method, unsigned int switchSpeed, unsigned int zeroSpeed, unsigned int hmAcc)
- ECAPIFUNC StartAxisHM(int slaveId, int axisIndex, int method, unsigned int switchSpeed, unsigned int zeroSpeed, unsigned int hmAcc, int homeOffset)
- ECAPIFUNC StartAxisHM(int masterId, int slaveId, int axisIndex, int method, unsigned int switchSpeed, unsigned int zeroSpeed, unsigned int hmAcc, int homeOffset)

## Signatures

```cpp
ECAPIFUNC StartAxisHM ( int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc )
```

```cpp
ECAPIFUNC StartAxisHM ( int masterId , int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc )
```

```cpp
ECAPIFUNC StartAxisHM ( int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc , int homeOffset )
```

```cpp
ECAPIFUNC StartAxisHM ( int masterId , int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc , int homeOffset )
```

## Overload 1

```cpp
ECAPIFUNC StartAxisHM ( int masterId , int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a42f5cc277c0c4d2a260117d60a2bfba6

Start the HM operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which HM operation will be started. [in] axisIndex ID of axis for which HM operation will be started. [in] method Homing
method (refer to manual of servo). [in] switchSpeed Operation velocity until the switch signal is detected. [in] zeroSpeed Operation velocity until the home position is detected. [in] hmAcc Acceleration and deceleration during the HM mode.

## Overload 2

```cpp
ECAPIFUNC StartAxisHM ( int masterId , int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc , int homeOffset )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1a7dd3ffac3e81e85939ad1eee445e15

Start the HM operation for a specified slave axis.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave with the axis for which HM operation will be started. [in] axisIndex ID of axis for which HM operation will be started. [in] method Homing
method (refer to manual of servo). [in] switchSpeed Operation velocity until the switch signal is detected. [in] zeroSpeed Operation velocity until the home position is detected. [in] hmAcc Acceleration and deceleration during the HM mode.
[in] homeOffset home offset after homing done.

## Overload 3

```cpp
ECAPIFUNC StartAxisHM ( int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a7e06dd8821193649851b92218c330371

Start the HM operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which HM operation will be started. [in] axisIndex ID of axis for which HM operation will be started. [in] method Homing method (refer to manual of servo). [in] switchSpeed Operation
velocity until the switch signal is detected. [in] zeroSpeed Operation velocity until the home position is detected. [in] hmAcc Acceleration and deceleration during the HM mode.

## Overload 4

```cpp
ECAPIFUNC StartAxisHM ( int slaveId , int axisIndex , int method , unsigned int switchSpeed , unsigned int zeroSpeed , unsigned int hmAcc , int homeOffset )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a188271ff402c1727e1c47c41a169e8b1

Start the HM operation for a specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which HM operation will be started. [in] axisIndex ID of axis for which HM operation will be started. [in] method Homing method (refer to manual of servo). [in] switchSpeed Operation
velocity until the switch signal is detected. [in] zeroSpeed Operation velocity until the home position is detected. [in] hmAcc Acceleration and deceleration during the HM mode. [in] homeOffset home offset after homing done.
