# wmx3Api::ecApi::Ecat::RegisterBroadcastRead

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::RegisterBroadcastRead
- RegisterBroadcastRead
- wmx3Api::ecApi::Ecat
- ECAPIFUNC RegisterBroadcastRead(int regAddr, int len, unsigned char* buff, unsigned short* wkc)
- ECAPIFUNC RegisterBroadcastRead(int masterId, int regAddr, int len, unsigned char* buff, unsigned short* wkc)
- ECAPIFUNC RegisterBroadcastRead(int regAddr, int len, EcRegisterBroadcastReadCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC RegisterBroadcastRead(int masterId, int regAddr, int len, EcRegisterBroadcastReadCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC RegisterBroadcastRead ( int regAddr , int len , unsigned char * buff , unsigned short * wkc )
```

```cpp
ECAPIFUNC RegisterBroadcastRead ( int masterId , int regAddr , int len , unsigned char * buff , unsigned short * wkc )
```

```cpp
ECAPIFUNC RegisterBroadcastRead ( int regAddr , int len , EcRegisterBroadcastReadCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC RegisterBroadcastRead ( int masterId , int regAddr , int len , EcRegisterBroadcastReadCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC RegisterBroadcastRead ( int masterId , int regAddr , int len , EcRegisterBroadcastReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9ad40f26741c6101ec3deb6f8d9c770c

Broadcast read data from all slaves' register addresses.

Parameters [in] masterId ID of the master whose slaves will be broadcast read. [in] regAddr Register address. [in] len Data length. [in] callbackFunc A pointer to a callback function which will be called when the register broadcast read
process is done. [in] waitTime An error will be returned if the register broadcast read process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC RegisterBroadcastRead ( int masterId , int regAddr , int len , unsigned char * buff , unsigned short * wkc )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a0483331634e07c6cf964c396c7369b93

Broadcast read data from all slaves' register addresses.

Parameters [in] masterId ID of the master whose slaves will be broadcast read. [in] regAddr Register address. [in] len Data length. [out] buff A pointer to an array which read data will be filled in. [out] wkc A pointer to an unsigned short
type to which the broadcast working count will be filled in.

## Overload 3

```cpp
ECAPIFUNC RegisterBroadcastRead ( int regAddr , int len , EcRegisterBroadcastReadCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1286d9e7dd6147e1191029b153aec943

Broadcast read data from all slaves' register addresses.

Parameters [in] regAddr Register address. [in] len Data length. [in] callbackFunc A pointer to a callback function which will be called when the register broadcast read process is done. [in] waitTime An error will be returned if the
register broadcast read process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC RegisterBroadcastRead ( int regAddr , int len , unsigned char * buff , unsigned short * wkc )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a1ece3b832d046ae2b9b36d078b791893

Broadcast read data from all slaves' register addresses.

Parameters [in] regAddr Register address. [in] len Data length. [out] buff A pointer to an array which read data will be filled in. [out] wkc A pointer to an unsigned short type to which the broadcast working count will be filled in.
