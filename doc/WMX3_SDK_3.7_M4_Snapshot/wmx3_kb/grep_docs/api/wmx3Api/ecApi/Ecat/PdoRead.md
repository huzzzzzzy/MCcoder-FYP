# wmx3Api::ecApi::Ecat::PdoRead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::PdoRead
- PdoRead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC PdoRead(int slaveId, int index, int subindex, int pdoBuffSize, unsigned char* pdoBuff, unsigned int* actualSize)
- ECAPIFUNC PdoRead(int masterId, int slaveId, int index, int subindex, int pdoBuffSize, unsigned char* pdoBuff, unsigned int* actualSize)

## Signatures

```cpp
ECAPIFUNC PdoRead ( int slaveId , int index , int subindex , int pdoBuffSize , unsigned char * pdoBuff , unsigned int * actualSize )
```

```cpp
ECAPIFUNC PdoRead ( int masterId , int slaveId , int index , int subindex , int pdoBuffSize , unsigned char * pdoBuff , unsigned int * actualSize )
```

## Overload 1

```cpp
ECAPIFUNC PdoRead ( int masterId , int slaveId , int index , int subindex , int pdoBuffSize , unsigned char * pdoBuff , unsigned int * actualSize )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9d89455cf33fd1ea80532b6ccb5f7ffa

Read data from the specified slave's Rx or Tx PDO.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave from which Rx or Tx PDO data will be read. [in] index PDO index. [in] subindex PDO subindex. [in] pdoBuffSize Size of pdoBuff. [out]
pdoBuff A pointer to an array to which the read PDO data will be filled in. [out] actualSize A pointer to an unsigned int type to which the actually read PDO size will be filled in.

Remarks If AllowPdoReadWrite:1 is not defined in the eni file, this function returns an error.

## Overload 2

```cpp
ECAPIFUNC PdoRead ( int slaveId , int index , int subindex , int pdoBuffSize , unsigned char * pdoBuff , unsigned int * actualSize )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a13fee7082b5e5327f67bcdbed10d7ebe

Read data from the specified slave's Rx or Tx PDO.

Parameters [in] slaveId ID of the slave from which Rx or Tx PDO data will be read. [in] index PDO index. [in] subindex PDO subindex. [in] pdoBuffSize Size of pdoBuff. [out] pdoBuff A pointer to an array to which the read PDO data will be
filled in. [out] actualSize A pointer to an unsigned int type to which the actually read PDO size will be filled in.
