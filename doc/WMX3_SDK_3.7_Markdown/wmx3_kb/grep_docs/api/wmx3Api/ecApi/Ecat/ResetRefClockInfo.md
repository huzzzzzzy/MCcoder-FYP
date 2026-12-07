# wmx3Api::ecApi::Ecat::ResetRefClockInfo

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::ecApi::Ecat

Aliases:
- wmx3Api::ecApi::Ecat::ResetRefClockInfo
- ResetRefClockInfo
- wmx3Api::ecApi::Ecat
- ECAPIFUNC ResetRefClockInfo()
- ECAPIFUNC ResetRefClockInfo(int masterId)

## Signatures

```cpp
ECAPIFUNC ResetRefClockInfo ( )
```

```cpp
ECAPIFUNC ResetRefClockInfo ( int masterId )
```

## Overload 1

```cpp
ECAPIFUNC ResetRefClockInfo ( )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aef44ed45d7d22159a8641bff171faf5f

Reset the reference clock information.

Remarks

After this function is called, the statistics information of minRefClockInterval , maxRefClockInterval , avgRefClockInterval , diffFromNextDcClock , minDiffFromNextDcClock , and maxDiffFromNextDcClock in EcMasterStatisticsInfo will be
reset.

## Overload 2

```cpp
ECAPIFUNC ResetRefClockInfo ( int masterId )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a231c9b381bb6cb45b7679811af7bb3d5

Reset the reference clock information.

Parameters [in] masterId ID of the master whose clock information will be reset.

Remarks

After this function is called, the statistics information of minRefClockInterval , maxRefClockInterval , avgRefClockInterval , diffFromNextDcClock , minDiffFromNextDcClock , and maxDiffFromNextDcClock in EcMasterStatisticsInfo will be
reset.
