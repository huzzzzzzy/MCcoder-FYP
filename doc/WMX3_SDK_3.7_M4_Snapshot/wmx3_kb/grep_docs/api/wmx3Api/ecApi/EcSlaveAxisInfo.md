# wmx3Api::ecApi::EcSlaveAxisInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcSlaveAxisInfo
- EcSlaveAxisInfo
- axisIndex
- digitalInputAddr
- digitalInputSize
- digitalOutputAddr
- digitalOutputSize
- pdoInfo
- operationMode
- targetReached
- followingError
- homingError
- homingAttained
- halt

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_slave_axis_info.html
- classwmx3_api_1_1ec_api_1_1_ec_slave_axis_info.html

Qualified members:
- wmx3Api::ecApi::EcSlaveAxisInfo::axisIndex :: int axisIndex
- wmx3Api::ecApi::EcSlaveAxisInfo::digitalInputAddr :: short digitalInputAddr
- wmx3Api::ecApi::EcSlaveAxisInfo::digitalInputSize :: unsigned short digitalInputSize
- wmx3Api::ecApi::EcSlaveAxisInfo::digitalOutputAddr :: short digitalOutputAddr
- wmx3Api::ecApi::EcSlaveAxisInfo::digitalOutputSize :: unsigned short digitalOutputSize
- wmx3Api::ecApi::EcSlaveAxisInfo::pdoInfo :: EcSlavePdoInfo pdoInfo
- wmx3Api::ecApi::EcSlaveAxisInfo::operationMode :: EcOperationMode::T operationMode
- wmx3Api::ecApi::EcSlaveAxisInfo::targetReached :: unsigned char targetReached
- wmx3Api::ecApi::EcSlaveAxisInfo::followingError :: unsigned char followingError
- wmx3Api::ecApi::EcSlaveAxisInfo::homingError :: unsigned char homingError
- wmx3Api::ecApi::EcSlaveAxisInfo::homingAttained :: unsigned char homingAttained
- wmx3Api::ecApi::EcSlaveAxisInfo::halt :: unsigned char halt

## Overview

This class describes the axis information in Slave.

## Data members

Data member: int axisIndex
Description: Axis index.

Data member: short digitalInputAddr
Description: Digital input IO address.

Data member: unsigned short digitalInputSize
Description: Digital input IO size.

Data member: short digitalOutputAddr
Description: Digital output IO address.

Data member: unsigned short digitalOutputSize
Description: Digital output IO size.

Data member: EcSlavePdoInfo pdoInfo
Description: PDO information of this axis.

Data member: EcOperationMode::T operationMode
Description: Current operation mode.

Data member: unsigned char targetReached
Description: Indicates bit 10 of Statusword (6041h). In general, it indicates the target reached state of PP, PV, TQ, and HM axes, but it depends on the specification of the servo drive. 0 is always stored for CSP, CSV, and CST axes.

Data member: unsigned char followingError
Description: Indicates bit 13 of Statusword (6041h). In general, it indicates the following error of PP and PV axes, but it depends on the specification of the servo drive. 0 is always stored for HM, TQ, CSP, CSV, and CST axes.

Data member: unsigned char homingError
Description: Indicates bit 13 of Statusword (6041h). In general, it indicates the homing error of HM axes, but it depends on the specification of the servo drive. 0 is always stored for PP, PV, TQ, CSP, CSV, and CST axes.

Data member: unsigned char homingAttained
Description: Indicates bit 12 of Statusword (6041h). In general, it indicates the homing attained state of HM axes, but it depends on the specification of the servo drive. 0 is always stored for PP, PV, TQ, CSP, CSV, and CST axes.

Data member: unsigned char halt
Description: Indicates bit 8 of Controlword (6040h). In general, it indicates the halt state of the axis, but it depends on the specifications of the servo drive.
