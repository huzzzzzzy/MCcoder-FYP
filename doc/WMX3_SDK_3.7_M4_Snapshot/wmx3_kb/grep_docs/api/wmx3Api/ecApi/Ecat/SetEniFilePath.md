# wmx3Api::ecApi::Ecat::SetEniFilePath

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::SetEniFilePath
- SetEniFilePath
- wmx3Api::ecApi::Ecat
- ECAPIFUNC SetEniFilePath(int slaveId, char* path, unsigned char oneshot = 1)
- ECAPIFUNC SetEniFilePath(int slaveId, wchar_t* path, unsigned char oneshot = 1)
- ECAPIFUNC SetEniFilePath(int masterId, int slaveId, char* path, unsigned char oneshot = 1)
- ECAPIFUNC SetEniFilePath(int masterId, int slaveId, wchar_t* path, unsigned char oneshot = 1)

## Signatures

```cpp
ECAPIFUNC SetEniFilePath ( int slaveId , char * path , unsigned char oneshot = 1 )
```

```cpp
ECAPIFUNC SetEniFilePath ( int slaveId , wchar_t * path , unsigned char oneshot = 1 )
```

```cpp
ECAPIFUNC SetEniFilePath ( int masterId , int slaveId , char * path , unsigned char oneshot = 1 )
```

```cpp
ECAPIFUNC SetEniFilePath ( int masterId , int slaveId , wchar_t * path , unsigned char oneshot = 1 )
```

## Overload 1

```cpp
ECAPIFUNC SetEniFilePath ( int masterId , int slaveId , char * path , unsigned char oneshot = 1 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a345a0e6d0b4dc110f3cd98915971d9b4

Set the ENI file path for specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose ENI file path will be set. [in] path File path specified as a null-terminated char type string. [in] oneshot Whether the specified
file path should be used as a one-shot or permanently.

Remarks

The default ENI file search path is the folder "C:\\eni". Using the "UseDef" or "EniFile[]" setting in ec_network.def can also change the ENI file search path. If ENI file path should be changed dynamically by API, this function can be
used. If 1 is specified to the "oneshot" parameter, the specified ENI file is used only once, regardless of whether communication is started successfully or not. If 0 is specified, the specified ENI file is used until the engine is
restarted.

## Overload 2

```cpp
ECAPIFUNC SetEniFilePath ( int masterId , int slaveId , wchar_t * path , unsigned char oneshot = 1 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a7aa680908ee9a7532a13b313196ef926

Set the ENI file path for specified slave.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose ENI file path will be set. [in] path File path specified as a null-terminated wchar_t type string. [in] oneshot Whether the specified
file path should be used as a one-shot or permanently.

Remarks

This function is a variation of SetEniFilePath (int masterId, int slaveId, char* path, unsigned char oneshot = 1) that accepts a wchar_t file path. Use this function when using Unicode character sets.

## Overload 3

```cpp
ECAPIFUNC SetEniFilePath ( int slaveId , char * path , unsigned char oneshot = 1 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ab20721ecffce5edda27f6edb4415aa0d

Set the ENI file path for specified slave.

Parameters [in] slaveId ID of the slave whose ENI file path will be set. [in] path File path specified as a null-terminated char type string. [in] oneshot Whether the specified file path should be used as a one-shot or permanently.

Remarks

The default ENI file search path is the folder "C:\\eni". Using the "UseDef" or "EniFile[]" setting in ec_network.def can also change the ENI file search path. If ENI file path should be changed dynamically by API, this function can be
used. If 1 is specified to the "oneshot" parameter, the specified ENI file is used only once, regardless of whether communication is started successfully or not. If 0 is specified, the specified ENI file is used until the engine is
restarted.

## Overload 4

```cpp
ECAPIFUNC SetEniFilePath ( int slaveId , wchar_t * path , unsigned char oneshot = 1 )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aecb3ed9e8b98af655c72fc636700efbf

Set the ENI file path for specified slave.

Parameters [in] slaveId ID of the slave whose ENI file path will be set. [in] path File path specified as a null-terminated wchar_t type string. [in] oneshot Whether the specified file path should be used as a one-shot or permanently.

Remarks

This function is a variation of SetEniFilePath (int slaveId, char* path, unsigned char oneshot = 1) that accepts a wchar_t file path. Use this function when using Unicode character sets.
