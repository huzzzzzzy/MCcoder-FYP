# wmx3Api::ecApi::EcLogInputPdo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcLogInputPdo
- EcLogInputPdo
- Signed
- Unsigned
- Hexadecimal
- slaveId
- type
- index
- subIndex

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_log_input_pdo.html
- classwmx3_api_1_1ec_api_1_1_ec_log_input_pdo.html
- classwmx3_api_1_1ec_api_1_1_ec_log_input_pdo.html

Qualified members:
- wmx3Api::ecApi::EcLogInputPdo::slaveId :: int slaveId
- wmx3Api::ecApi::EcLogInputPdo::type :: DataType type
- wmx3Api::ecApi::EcLogInputPdo::index :: unsigned int index
- wmx3Api::ecApi::EcLogInputPdo::subIndex :: unsigned int subIndex

Enum values:
- wmx3Api::ecApi::EcLogInputPdo::Signed
- wmx3Api::ecApi::EcLogInputPdo::Unsigned
- wmx3Api::ecApi::EcLogInputPdo::Hexadecimal

## Overview

This class specifies the info of pdo whose data to be collected.

## Data members

Data member: int slaveId
Description: Id of the slave whose pdo data to be logged.

Data member: DataType type
Description: The type of collected pdo data to be logged.

Data member: unsigned int index
Description: Index of pdo.

Data member: unsigned int subIndex
Description: Subindex of pdo.

## Enumerator documentation

Enumerator: wmx3Api::ecApi::EcLogInputPdo::Signed
Description: Log the data as signed number.

Enumerator: wmx3Api::ecApi::EcLogInputPdo::Unsigned
Description: Log the data as unsigned number.

Enumerator: wmx3Api::ecApi::EcLogInputPdo::Hexadecimal
Description: Log the data as hexadecimal number.
