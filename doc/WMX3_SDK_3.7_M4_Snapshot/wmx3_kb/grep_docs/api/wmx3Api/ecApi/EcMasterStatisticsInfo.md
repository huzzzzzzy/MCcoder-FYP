# wmx3Api::ecApi::EcMasterStatisticsInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcMasterStatisticsInfo
- EcMasterStatisticsInfo
- commPeriod
- cycleCounter
- txDelay
- minTxDelay
- maxTxDelay
- packetLoss
- packetTimeout
- packetLossMode
- packetTimeoutMode
- minRefClockInterval
- maxRefClockInterval
- avgRefClockInterval
- curRefClock
- nextDcClock
- diffFromNextDcClock
- minDiffFromNextDcClock
- maxDiffFromNextDcClock
- totalAxesNum
- totalRxPdoSize
- totalTxPdoSize
- totalInputSize
- totalOutputSize
- overCycle
- ringNum
- numOfCyclicFrames
- hcState
- hcAbortCode
- hcErrorCode

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_master_statistics_info.html
- classwmx3_api_1_1ec_api_1_1_ec_master_statistics_info.html

Qualified members:
- wmx3Api::ecApi::EcMasterStatisticsInfo::commPeriod :: long commPeriod
- wmx3Api::ecApi::EcMasterStatisticsInfo::cycleCounter :: long long cycleCounter
- wmx3Api::ecApi::EcMasterStatisticsInfo::txDelay :: unsigned int txDelay
- wmx3Api::ecApi::EcMasterStatisticsInfo::minTxDelay :: unsigned int minTxDelay
- wmx3Api::ecApi::EcMasterStatisticsInfo::maxTxDelay :: unsigned int maxTxDelay
- wmx3Api::ecApi::EcMasterStatisticsInfo::packetLoss :: unsigned int packetLoss
- wmx3Api::ecApi::EcMasterStatisticsInfo::packetTimeout :: unsigned int packetTimeout
- wmx3Api::ecApi::EcMasterStatisticsInfo::minRefClockInterval :: unsigned long long minRefClockInterval
- wmx3Api::ecApi::EcMasterStatisticsInfo::maxRefClockInterval :: unsigned long long maxRefClockInterval
- wmx3Api::ecApi::EcMasterStatisticsInfo::avgRefClockInterval :: unsigned long long avgRefClockInterval
- wmx3Api::ecApi::EcMasterStatisticsInfo::curRefClock :: unsigned long long curRefClock
- wmx3Api::ecApi::EcMasterStatisticsInfo::nextDcClock :: unsigned long long nextDcClock
- wmx3Api::ecApi::EcMasterStatisticsInfo::diffFromNextDcClock :: int diffFromNextDcClock
- wmx3Api::ecApi::EcMasterStatisticsInfo::minDiffFromNextDcClock :: int minDiffFromNextDcClock
- wmx3Api::ecApi::EcMasterStatisticsInfo::maxDiffFromNextDcClock :: int maxDiffFromNextDcClock
- wmx3Api::ecApi::EcMasterStatisticsInfo::totalAxesNum :: unsigned int totalAxesNum
- wmx3Api::ecApi::EcMasterStatisticsInfo::totalRxPdoSize :: unsigned int totalRxPdoSize
- wmx3Api::ecApi::EcMasterStatisticsInfo::totalTxPdoSize :: unsigned int totalTxPdoSize
- wmx3Api::ecApi::EcMasterStatisticsInfo::totalInputSize :: unsigned int totalInputSize
- wmx3Api::ecApi::EcMasterStatisticsInfo::totalOutputSize :: unsigned int totalOutputSize
- wmx3Api::ecApi::EcMasterStatisticsInfo::overCycle :: unsigned int overCycle
- wmx3Api::ecApi::EcMasterStatisticsInfo::ringNum :: unsigned int ringNum
- wmx3Api::ecApi::EcMasterStatisticsInfo::numOfCyclicFrames :: unsigned int numOfCyclicFrames
- wmx3Api::ecApi::EcMasterStatisticsInfo::hcState :: EcHotconnectState::T hcState
- wmx3Api::ecApi::EcMasterStatisticsInfo::hcAbortCode :: EcHotconnectAbortCode::T hcAbortCode
- wmx3Api::ecApi::EcMasterStatisticsInfo::hcErrorCode :: long hcErrorCode

## Overview

This class describes the Master statistics information.

## Data members

Data member: long commPeriod
Description: Communication period. Unit: us.

Data member: long long cycleCounter
Description: Cyclic Counter.

Data member: unsigned int txDelay
Description: Average transmission delay. [100ns].

Data member: unsigned int minTxDelay
Description: Minimum transmission delay. [100ns].

Data member: unsigned int maxTxDelay
Description: Maximum transmission delay. [100ns].

Data member: unsigned int packetLoss
Description: Number of lost packet.

Data member: unsigned int packetTimeout
Description: Number of timeout packet.

Data member: unsigned int packetLossMode [4]
Description: Number of lost packet of each index mode.

Data member: unsigned int packetTimeoutMode [4]
Description: Number of timeout packet of each index mode.

Data member: unsigned long long minRefClockInterval
Description: Minimum reference clock interval. [ns].

Data member: unsigned long long maxRefClockInterval
Description: Maximum reference clock interval. [ns].

Data member: unsigned long long avgRefClockInterval
Description: Average reference clock interval. [ns].

Data member: unsigned long long curRefClock
Description: Current reference clock. [ns].

Data member: unsigned long long nextDcClock
Description: Next DC clock. [ns].

Data member: int diffFromNextDcClock
Description: Average time interval to next DC clock. [ns].

Data member: int minDiffFromNextDcClock
Description: Minimum time interval to next DC clock. [ns].

Data member: int maxDiffFromNextDcClock
Description: Maximum time interval to next DC clock. [ns].

Data member: unsigned int totalAxesNum
Description: Total number of axes.

Data member: unsigned int totalRxPdoSize
Description: Total Rx PDO size.

Data member: unsigned int totalTxPdoSize
Description: Total Tx PDO size.

Data member: unsigned int totalInputSize
Description: Total Input IO size.

Data member: unsigned int totalOutputSize
Description: Total Output IO size.

Data member: unsigned int overCycle
Description: Number of cycles that were skipped because of long process time.

Data member: unsigned int ringNum
Description: Number of ring topologies in the network.

Data member: unsigned int numOfCyclicFrames
Description: Number of cyclic frames.

Data member: EcHotconnectState::T hcState
Description: Current hot connect state.

Data member: EcHotconnectAbortCode::T hcAbortCode
Description: Abort code of hot connect.

Data member: long hcErrorCode
Description: Error code of hot connect.
