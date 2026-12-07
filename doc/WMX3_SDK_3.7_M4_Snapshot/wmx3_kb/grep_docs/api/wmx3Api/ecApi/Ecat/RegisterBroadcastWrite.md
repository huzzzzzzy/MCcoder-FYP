# wmx3Api::ecApi::Ecat::RegisterBroadcastWrite

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::RegisterBroadcastWrite
- RegisterBroadcastWrite
- wmx3Api::ecApi::Ecat
- ECAPIFUNC RegisterBroadcastWrite(int regAddr, int len, unsigned char* data, unsigned short* wkc)
- ECAPIFUNC RegisterBroadcastWrite(int masterId, int regAddr, int len, unsigned char* data, unsigned short* wkc)
- ECAPIFUNC RegisterBroadcastWrite(int regAddr, int len, unsigned char* data, EcRegisterBroadcastWriteCallBack callbackFunc, unsigned int waitTime)
- ECAPIFUNC RegisterBroadcastWrite(int masterId, int regAddr, int len, unsigned char* data, EcRegisterBroadcastWriteCallBack callbackFunc, unsigned int waitTime)

## Signatures

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int regAddr , int len , unsigned char * data , unsigned short * wkc )
```

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int masterId , int regAddr , int len , unsigned char * data , unsigned short * wkc )
```

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int regAddr , int len , unsigned char * data , EcRegisterBroadcastWriteCallBack callbackFunc , unsigned int waitTime )
```

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int masterId , int regAddr , int len , unsigned char * data , EcRegisterBroadcastWriteCallBack callbackFunc , unsigned int waitTime )
```

## Overload 1

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int masterId , int regAddr , int len , unsigned char * data , EcRegisterBroadcastWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a39a0868cad52020249e50521bdbe78e5

Broadcast write data to all slaves' register addresses.

Parameters [in] masterId ID of the master whose slaves will be broadcast written. [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be broadcasted. [in] callbackFunc A pointer to a callback
function which will be called when the register broadcast write process is done. [in] waitTime An error will be returned if the register broadcast write process is not finished within the specified wait time.

## Overload 2

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int masterId , int regAddr , int len , unsigned char * data , unsigned short * wkc )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a79910cf0929dc747ed8c512133c102d4

Broadcast write data to all slaves' register addresses.

Parameters [in] masterId ID of the master whose slaves will be broadcast written. [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be broadcasted. [out] wkc A pointer to an unsigned short type
to which the broadcast working count will be filled in.

## Overload 3

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int regAddr , int len , unsigned char * data , EcRegisterBroadcastWriteCallBack callbackFunc , unsigned int waitTime )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a62a46e9399db8bc3204da7b13f327bcd

Broadcast write data to all slaves' register addresses.

Parameters [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be broadcasted. [in] callbackFunc A pointer to a callback function which will be called when the register broadcast write process is
done. [in] waitTime An error will be returned if the register broadcast write process is not finished within the specified wait time.

## Overload 4

```cpp
ECAPIFUNC RegisterBroadcastWrite ( int regAddr , int len , unsigned char * data , unsigned short * wkc )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a5c3f17d584f9ee740b3bc854134d4776

Broadcast write data to all slaves' register addresses.

Parameters [in] regAddr Register address. [in] len Data length. [in] data Data array containing the data to be broadcasted. [out] wkc A pointer to an unsigned short type to which the broadcast working count will be filled in.
