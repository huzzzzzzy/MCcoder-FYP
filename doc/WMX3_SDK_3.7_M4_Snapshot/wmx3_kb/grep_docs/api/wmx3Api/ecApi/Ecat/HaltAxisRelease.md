# wmx3Api::ecApi::Ecat::HaltAxisRelease

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::HaltAxisRelease
- HaltAxisRelease
- wmx3Api::ecApi::Ecat
- ECAPIFUNC HaltAxisRelease(int slaveId, int axisIndex)
- ECAPIFUNC HaltAxisRelease(int masterId, int slaveId, int axisIndex)

## Signatures

```cpp
ECAPIFUNC HaltAxisRelease ( int slaveId , int axisIndex )
```

```cpp
ECAPIFUNC HaltAxisRelease ( int masterId , int slaveId , int axisIndex )
```

## Overload 1

```cpp
ECAPIFUNC HaltAxisRelease ( int masterId , int slaveId , int axisIndex )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa8e33cd51f45a3bd6c565b2bade8e7c0

Release the halt state for a specified slave axis.

Parameters [in] masterId ID of the master of the slave whose axis halt state will be released. [in] slaveId ID of the slave whose axis halt state will be released. [in] axisIndex ID of the axis for which halt state will be released.

## Overload 2

```cpp
ECAPIFUNC HaltAxisRelease ( int slaveId , int axisIndex )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ae00376abcf6f0b5e8ee8ef392c498be0

Release the halt state for a specified slave axis.

Parameters [in] slaveId ID of the slave whose axis halt state will be released. [in] axisIndex ID of the axis for which halt state will be released.
