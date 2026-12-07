# wmx3Api::ecApi::Ecat::SetOutputByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SetOutputByte
- SetOutputByte
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SetOutputByte(int slaveId, int byte, unsigned char data)
- ECAPIFUNC SetOutputByte(int masterId, int slaveId, int byte, unsigned char data)

## Signatures

```cpp
ECAPIFUNC SetOutputByte ( int slaveId , int byte , unsigned char data )
```

```cpp
ECAPIFUNC SetOutputByte ( int masterId , int slaveId , int byte , unsigned char data )
```

## Overload 1

```cpp
ECAPIFUNC SetOutputByte ( int masterId , int slaveId , int byte , unsigned char data )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#acd0923e3d016c0ed5b84d8363cfba44f

Set the value of an output byte for a slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the byte to set. [in] data The value to set the byte to.

## Overload 2

```cpp
ECAPIFUNC SetOutputByte ( int slaveId , int byte , unsigned char data )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a62c7277f0378d4fc4cc5ec5ac03535b6

Set the value of an output byte for a slave.

Parameters [in] slaveId ID of the slave. [in] byte The byte address (within the slave) of the byte to set. [in] data The value to set the byte to.
