# wmx3Api::ecApi::Ecat::SetOutputBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SetOutputBit
- SetOutputBit
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SetOutputBit(int slaveId, int byte, int bit, unsigned char data)
- ECAPIFUNC SetOutputBit(int masterId, int slaveId, int byte, int bit, unsigned char data)

## Signatures

```cpp
ECAPIFUNC SetOutputBit ( int slaveId , int byte , int bit , unsigned char data )
```

```cpp
ECAPIFUNC SetOutputBit ( int masterId , int slaveId , int byte , int bit , unsigned char data )
```

## Overload 1

```cpp
ECAPIFUNC SetOutputBit ( int masterId , int slaveId , int byte , int bit , unsigned char data )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ab5bfdd6bf4c93d1bbfeb40844e124e5f

Set the value of an output bit for a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the bit to set. [in] bit The bit offset of the bit to set. [in] data The value to set the
bit to.

## Overload 2

```cpp
ECAPIFUNC SetOutputBit ( int slaveId , int byte , int bit , unsigned char data )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac99a9a9e499c6c0326020ef6c5b6c295

Set the value of an output bit for a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the bit to set. [in] bit The bit offset of the bit to set. [in] data The value to set the bit to.

Remarks If AllowPdoReadWrite:1 is not defined in the eni file, this function returns an error.
