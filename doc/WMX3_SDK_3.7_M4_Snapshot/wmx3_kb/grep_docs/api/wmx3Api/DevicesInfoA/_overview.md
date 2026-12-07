# wmx3Api::DevicesInfoA

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DevicesInfoA
- DevicesInfoA
- DevicesInfo
- count
- devices

Source pages:
- classwmx3_api_1_1_devices_info_a.html
- classwmx3_api_1_1_devices_info_a.html

Qualified members:
- wmx3Api::DevicesInfoA::count :: unsigned int count

## Overview

This class contains the information of all existing devices.

## Data members

Data member: unsigned int count
Description: The number of devices that exist.

Data member: DeviceInfoA devices [ constants::maxDevices ]
Description: An array containing the information of each device. The first "count" indices contain the device information.
