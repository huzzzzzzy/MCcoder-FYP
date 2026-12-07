# wmx3Api::ecApi::Ecat::GetMasterInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetMasterInfo
- GetMasterInfo
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetMasterInfo(EcMasterInfo* master)
- ECAPIFUNC GetMasterInfo(int masterId, EcMasterInfo* master)

## Signatures

```cpp
ECAPIFUNC GetMasterInfo ( EcMasterInfo * master )
```

```cpp
ECAPIFUNC GetMasterInfo ( int masterId , EcMasterInfo * master )
```

## Overload 1

```cpp
ECAPIFUNC GetMasterInfo ( EcMasterInfo * master )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aedebe1cfc8bb447421905aed8ed72e9f

Read the current master information from the engine.

Parameters [out] master A pointer to a EcMasterInfo class that will be filled in with the current master information.

## Overload 2

```cpp
ECAPIFUNC GetMasterInfo ( int masterId , EcMasterInfo * master )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac4c97e0b8f36d2d2ebd88ff69ac23da6

Read the specified master information from the engine.

Parameters [in] masterId ID of the master whose information will be obtained. [out] master A pointer to a EcMasterInfo class that will be filled in with the specified master information.
