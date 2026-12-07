# wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription
- EcSlaveSdoInfoEntryDescription
- index
- subIndex
- valueInfo
- dataType
- bitLen
- objectAccess
- unitType
- defaultValue
- minimumValue
- maximumValue
- name

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_slave_sdo_info_entry_description.html
- classwmx3_api_1_1ec_api_1_1_ec_slave_sdo_info_entry_description.html

Qualified members:
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::index :: unsigned short index
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::subIndex :: unsigned char subIndex
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::valueInfo :: unsigned char valueInfo
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::dataType :: unsigned short dataType
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::bitLen :: unsigned short bitLen
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::objectAccess :: unsigned short objectAccess
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::unitType :: unsigned short unitType
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::defaultValue :: int defaultValue
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::minimumValue :: int minimumValue
- wmx3Api::ecApi::EcSlaveSdoInfoEntryDescription::maximumValue :: int maximumValue

## Overview

This class describes the Entry Description in ED list.

## Data members

Data member: unsigned short index
Description: ED index.

Data member: unsigned char subIndex
Description: ED subindex.

Data member: unsigned char valueInfo
Description: ED value info.

Data member: unsigned short dataType
Description: ED data type.

Data member: unsigned short bitLen
Description: ED bit length.

Data member: unsigned short objectAccess
Description: ED object access attribute.

Data member: unsigned short unitType
Description: ED unit type.

Data member: int defaultValue
Description: ED default value.

Data member: int minimumValue
Description: ED minimum value.

Data member: int maximumValue
Description: ED maximum value.

Data member: char name [ constants::maxSdoInfoNameLen ]
Description: ED name.
