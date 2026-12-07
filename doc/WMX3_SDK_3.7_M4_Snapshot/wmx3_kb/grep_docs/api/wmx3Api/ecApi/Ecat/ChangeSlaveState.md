# wmx3Api::ecApi::Ecat::ChangeSlaveState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::ChangeSlaveState
- ChangeSlaveState
- wmx3Api::ecApi::Ecat
- ECAPIFUNC ChangeSlaveState(int slaveId, EcStateMachine::T state, int* errorCode)
- ECAPIFUNC ChangeSlaveState(int masterId, int slaveId, EcStateMachine::T state, int* errorCode)

## Signatures

```cpp
ECAPIFUNC ChangeSlaveState ( int slaveId , EcStateMachine::T state , int * errorCode )
```

```cpp
ECAPIFUNC ChangeSlaveState ( int masterId , int slaveId , EcStateMachine::T state , int * errorCode )
```

## Overload 1

```cpp
ECAPIFUNC ChangeSlaveState ( int masterId , int slaveId , EcStateMachine::T state , int * errorCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a4b1aaa6eb60923806c74541ff5ddcaa8

Change the specified slave state.

Parameters [in] masterId ID of the master whose slave will be operated. [in] slaveId ID of the slave whose state will be changed. [in] state The state to change the specified slave to. [out] errorCode AL status code when slave state change
failed.

## Overload 2

```cpp
ECAPIFUNC ChangeSlaveState ( int slaveId , EcStateMachine::T state , int * errorCode )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#a9570cd2cd732493004925c6310d459cd

Change the specified slave state.

Parameters [in] slaveId ID of the slave whose state will be changed. [in] state The state to change the specified slave to. [out] errorCode AL status code when slave state change failed.
