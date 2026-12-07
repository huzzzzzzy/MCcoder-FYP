# wmx3Api::ecApi::Ecat::ClearTxPdoWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::ClearTxPdoWrite
- ClearTxPdoWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC ClearTxPdoWrite(int slaveId, int index, int subindex)
- ECAPIFUNC ClearTxPdoWrite(int masterId, int slaveId, int index, int subindex)

## Signatures

```cpp
ECAPIFUNC ClearTxPdoWrite ( int slaveId , int index , int subindex )
```

```cpp
ECAPIFUNC ClearTxPdoWrite ( int masterId , int slaveId , int index , int subindex )
```

## Overload 1

```cpp
ECAPIFUNC ClearTxPdoWrite ( int masterId , int slaveId , int index , int subindex )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a69143d5114c727cd2928f588ed528ec0

Clear the data which is being written to Tx PDO. Instead, the internal Tx PDO data of EcPlatform will be written.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave to which the Tx PDO data will be written. [in] index PDO index. [in] subindex PDO subindex.

## Overload 2

```cpp
ECAPIFUNC ClearTxPdoWrite ( int slaveId , int index , int subindex )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a3de81610aec43381fe5558c04eba5c45

Clear the data which is being written to Tx PDO. Instead, the internal Tx PDO data of EcPlatform will be written.

Parameters [in] slaveId ID of the slave to which the Tx PDO data will be written. [in] index PDO index. [in] subindex PDO subindex.

Remarks If AllowPdoReadWrite:1 is not defined in the eni file, this function returns an error. The value to be written is the logical conjunction of pdoData and mask. However, the masks 0x00000000 and 0xFFFFFFFFFF have the same meaning.
This function returns an error if a specific PDO Index is given in the argument index, if AllowPdoReadWrite:1 is defined in the eni file but the mask is 0x00000000. This is a safety mechanism to prevent overwriting of variables used in
motion control. To enable PDO write in all cases, in addition to defining AllowPdoReadWrite:1 in the eni file, provide 0xFFFFFFFFFF for the argument mask. The specific PDO Indexes are as follows:

PDO Index | Name
0x6040 | ControlWord
0x6060 | ModesOfOperation
0x607A | TargetPosition
0x60FF | TargetVelocity
0x6071 | TargetTorque
0x6072 | MaxTorque
0x60E0 | PositiveTorqueLimit
0x60E1 | NegativeTorqueLimit
0x60B8 | TouchProbeFunction
0x607F | MaxProfileVelocity
0x60B1 | VelocityOffset
0x60B2 | TorqueOffset
0x6080 | MaxMotorSpeed
0x60FE | DigitalOutput
