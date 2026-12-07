# wmx3Api::DevicesInfoA

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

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
