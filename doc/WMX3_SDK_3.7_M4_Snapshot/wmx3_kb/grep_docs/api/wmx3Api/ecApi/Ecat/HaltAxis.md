# wmx3Api::ecApi::Ecat::HaltAxis

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::HaltAxis
- HaltAxis
- wmx3Api::ecApi::Ecat
- ECAPIFUNC HaltAxis(int slaveId, int axisIndex)
- ECAPIFUNC HaltAxis(int masterId, int slaveId, int axisIndex)

## Signatures

```cpp
ECAPIFUNC HaltAxis ( int slaveId , int axisIndex )
```

```cpp
ECAPIFUNC HaltAxis ( int masterId , int slaveId , int axisIndex )
```

## Overload 1

```cpp
ECAPIFUNC HaltAxis ( int masterId , int slaveId , int axisIndex )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9f5f8fc2e4b3e026227aff5ab6efc8fd

Halt the specified slave axis.

Parameters [in] masterId ID of the master of the slave with the axis for which will be halted. [in] slaveId ID of the slave with the axis for which will be halted. [in] axisIndex ID of the axis for which will be halted.

## Overload 2

```cpp
ECAPIFUNC HaltAxis ( int slaveId , int axisIndex )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0446dc71e956fe4b8daa07e5cbe61f20

Halt the specified slave axis.

Parameters [in] slaveId ID of the slave with the axis for which will be halted. [in] axisIndex ID of the axis for which will be halted.
