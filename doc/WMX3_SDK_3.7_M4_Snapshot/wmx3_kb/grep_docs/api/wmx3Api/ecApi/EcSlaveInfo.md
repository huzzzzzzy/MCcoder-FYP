# wmx3Api::ecApi::EcSlaveInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcSlaveInfo
- EcSlaveInfo
- id
- position
- address
- vendorId
- productCode
- revisionNo
- serialNo
- alias
- numOfAxes
- axisInfo
- state
- alStatusCode
- offline
- inaccessible
- newSlave
- reverseSlave
- dcSupport
- dcWidth
- portState
- neighbor
- propagaDelay
- systemTime
- systemTimeOffset
- startTime
- inputAddr
- inputSize
- outputAddr
- outputSize
- rxLogicAddr
- rxPhyAddr
- rxSize
- txLogicAddr
- txPhyAddr
- txSize

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_slave_info.html
- classwmx3_api_1_1ec_api_1_1_ec_slave_info.html

Qualified members:
- wmx3Api::ecApi::EcSlaveInfo::id :: int id
- wmx3Api::ecApi::EcSlaveInfo::position :: short position
- wmx3Api::ecApi::EcSlaveInfo::address :: short address
- wmx3Api::ecApi::EcSlaveInfo::vendorId :: unsigned int vendorId
- wmx3Api::ecApi::EcSlaveInfo::productCode :: unsigned int productCode
- wmx3Api::ecApi::EcSlaveInfo::revisionNo :: unsigned int revisionNo
- wmx3Api::ecApi::EcSlaveInfo::serialNo :: unsigned int serialNo
- wmx3Api::ecApi::EcSlaveInfo::alias :: unsigned int alias
- wmx3Api::ecApi::EcSlaveInfo::numOfAxes :: unsigned int numOfAxes
- wmx3Api::ecApi::EcSlaveInfo::state :: EcStateMachine::T state
- wmx3Api::ecApi::EcSlaveInfo::alStatusCode :: unsigned short alStatusCode
- wmx3Api::ecApi::EcSlaveInfo::offline :: unsigned char offline
- wmx3Api::ecApi::EcSlaveInfo::inaccessible :: unsigned char inaccessible
- wmx3Api::ecApi::EcSlaveInfo::newSlave :: unsigned char newSlave
- wmx3Api::ecApi::EcSlaveInfo::reverseSlave :: unsigned char reverseSlave
- wmx3Api::ecApi::EcSlaveInfo::dcSupport :: unsigned char dcSupport
- wmx3Api::ecApi::EcSlaveInfo::dcWidth :: unsigned char dcWidth
- wmx3Api::ecApi::EcSlaveInfo::propagaDelay :: unsigned int propagaDelay
- wmx3Api::ecApi::EcSlaveInfo::systemTime :: unsigned long long systemTime
- wmx3Api::ecApi::EcSlaveInfo::systemTimeOffset :: unsigned long long systemTimeOffset
- wmx3Api::ecApi::EcSlaveInfo::startTime :: unsigned long long startTime
- wmx3Api::ecApi::EcSlaveInfo::inputAddr :: unsigned short inputAddr
- wmx3Api::ecApi::EcSlaveInfo::inputSize :: unsigned short inputSize
- wmx3Api::ecApi::EcSlaveInfo::outputAddr :: unsigned short outputAddr
- wmx3Api::ecApi::EcSlaveInfo::outputSize :: unsigned short outputSize
- wmx3Api::ecApi::EcSlaveInfo::rxLogicAddr :: unsigned int rxLogicAddr
- wmx3Api::ecApi::EcSlaveInfo::rxPhyAddr :: unsigned int rxPhyAddr
- wmx3Api::ecApi::EcSlaveInfo::rxSize :: unsigned int rxSize
- wmx3Api::ecApi::EcSlaveInfo::txLogicAddr :: unsigned int txLogicAddr
- wmx3Api::ecApi::EcSlaveInfo::txPhyAddr :: unsigned int txPhyAddr
- wmx3Api::ecApi::EcSlaveInfo::txSize :: unsigned int txSize

## Overview

This class describes the Slave information.

## Data members

Data member: int id
Description: Slave ID.

Data member: short position
Description: Slave position in EtherCAT.

Data member: short address
Description: Slave address in EtherCAT.

Data member: unsigned int vendorId
Description: Slave vendor ID.

Data member: unsigned int productCode
Description: Slave product code.

Data member: unsigned int revisionNo
Description: Slave revision number.

Data member: unsigned int serialNo
Description: Slave serial number.

Data member: unsigned int alias
Description: Slave alias.

Data member: unsigned int numOfAxes
Description: Number of axes this slave has.

Data member: EcSlaveAxisInfo axisInfo [ constants::maxSlaveAxes ]
Description: Each axis information.

Data member: EcStateMachine::T state
Description: Current slave state.

Data member: unsigned short alStatusCode
Description: Current slave AL status code.

Data member: unsigned char offline
Description: 1 if this slave is offline and 0 otherwise.

Data member: unsigned char inaccessible
Description: 1 if this slave is inaccessible and 0 otherwise.

Data member: unsigned char newSlave
Description: 1 if this slave is a new slave and 0 otherwise.

Data member: unsigned char reverseSlave
Description: 1 if this slave is a reverse connected slave and 0 otherwise.

Data member: unsigned char dcSupport
Description: 1 if this slave supports DC and 0 otherwise.

Data member: unsigned char dcWidth
Description: DC width that this slave supports, 0: none, 1: 32bit, 2: 64bit.

Data member: unsigned char portState [4]
Description: Each port state, bit0: Physical link, bit1: Loop, bit2: Communication.

Data member: int neighbor [4]
Description: Slave ID of the device connected to each port of this slave. -2: master, -1: not slave connected, otherwise: slave ID.

Data member: unsigned int propagaDelay
Description: Propagation delay from the master DC slave to this slave.

Data member: unsigned long long systemTime
Description: System time of this slave.

Data member: unsigned long long systemTimeOffset
Description: System time offset of this slave.

Data member: unsigned long long startTime
Description: Start time of this slave.

Data member: unsigned short inputAddr
Description: Input IO address of this slave.

Data member: unsigned short inputSize
Description: Input IO size of this slave.

Data member: unsigned short outputAddr
Description: Output IO address of this slave.

Data member: unsigned short outputSize
Description: Output IO size of this slave.

Data member: unsigned int rxLogicAddr
Description: Rx PDO logic address of this slave.

Data member: unsigned int rxPhyAddr
Description: Rx PDO physical address of this slave.

Data member: unsigned int rxSize
Description: Rx PDO size of this slave.

Data member: unsigned int txLogicAddr
Description: Tx PDO logic address of this slave.

Data member: unsigned int txPhyAddr
Description: Tx PDO physical address of this slave.

Data member: unsigned int txSize
Description: Tx PDO size of this slave.
