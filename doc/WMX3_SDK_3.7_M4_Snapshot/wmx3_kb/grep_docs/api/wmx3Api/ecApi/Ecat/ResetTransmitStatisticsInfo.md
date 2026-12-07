# wmx3Api::ecApi::Ecat::ResetTransmitStatisticsInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::ResetTransmitStatisticsInfo
- ResetTransmitStatisticsInfo
- ECAPIFUNC ResetTransmitStatisticsInfo()
- wmx3Api::ecApi::Ecat
- ECAPIFUNC ResetTransmitStatisticsInfo(int masterId)

## Signatures

```cpp
ECAPIFUNC ResetTransmitStatisticsInfo ( )
```

```cpp
ECAPIFUNC ResetTransmitStatisticsInfo ( int masterId )
```

## Overload 1

```cpp
ECAPIFUNC ResetTransmitStatisticsInfo ( )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#ac9e1c4bc11946aef87b237867f25d24d

Reset the transmission statistics information.

Remarks

After this function is called, the statistics information of txDelay , minTxDelay , maxTxDelay , packetLoss , and packetTimeout in EcMasterStatisticsInfo will be reset.

## Overload 2

```cpp
ECAPIFUNC ResetTransmitStatisticsInfo ( int masterId )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a24ed4aea4340a89fd8b68453f3ac1de2

Reset the transmission statistics information.

Parameters [in] masterId ID of the master whose transmission statistics information will be reset.

Remarks

After this function is called, the statistics information of txDelay , minTxDelay , maxTxDelay , packetLoss , and packetTimeout in EcMasterStatisticsInfo will be reset.
