# wmx3Api::DeviceInfoA

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DeviceInfoA
- DeviceInfoA
- DeviceInfo
- id
- type
- watchdog
- watchdogCount
- name

Source pages:
- classwmx3_api_1_1_device_info_a.html
- classwmx3_api_1_1_device_info_a.html

Qualified members:
- wmx3Api::DeviceInfoA::id :: unsigned int id
- wmx3Api::DeviceInfoA::type :: DeviceType::T type
- wmx3Api::DeviceInfoA::watchdog :: unsigned int watchdog
- wmx3Api::DeviceInfoA::watchdogCount :: unsigned int watchdogCount

## Overview

This class contains the information of a device. Each device represents a channel through which a user application process may send commands to the engine.

## Data members

Data member: unsigned int id
Description: The id number of the device. Each device is assigned a unique id number.

Data member: DeviceType::T type
Description: The type of the device.

Data member: unsigned int watchdog
Description: The watchdog timeout value.

Data member: unsigned int watchdogCount
Description: The current watchdog counter value.

Data member: char name [ constants::maxDeviceName ]
Description: The name of the device. This string is empty until the device is named using the appropriate function.
