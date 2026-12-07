# wmx3Api::ecApi::Ecat::ScanNetwork

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::ScanNetwork
- ScanNetwork
- ECAPIFUNC ScanNetwork()
- wmx3Api::ecApi::Ecat
- ECAPIFUNC ScanNetwork(int masterId)

## Signatures

```cpp
ECAPIFUNC ScanNetwork ( )
```

```cpp
ECAPIFUNC ScanNetwork ( int masterId )
```

## Overload 1

```cpp
ECAPIFUNC ScanNetwork ( )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a6db6884a3f785d4f2e3300ef0330de6e

Scan the network topology.

Remarks

The scan result updates the master information obtained by function GetMasterInfo .

## Overload 2

```cpp
ECAPIFUNC ScanNetwork ( int masterId )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a04a1281457f2fe0e9f8b0684ce099483

Scan the network topology.

Parameters [in] masterId ID of the master whose network will be scanned.

Remarks

The scan result updates the master information obtained by function GetMasterInfo .
