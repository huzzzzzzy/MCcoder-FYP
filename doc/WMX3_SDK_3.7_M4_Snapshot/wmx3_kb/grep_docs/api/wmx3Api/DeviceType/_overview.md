# wmx3Api::DeviceType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DeviceType
- DeviceType
- DeviceTypeNormal
- DeviceTypeLowPriority
- DeviceTypeExitWOCnt
- DeviceTypeLowpriorityExitWOCnt

Source pages:
- classwmx3_api_1_1_device_type.html
- classwmx3_api_1_1_device_type.html

Enum values:
- wmx3Api::DeviceType::DeviceTypeNormal
- wmx3Api::DeviceType::DeviceTypeLowPriority
- wmx3Api::DeviceType::DeviceTypeExitWOCnt
- wmx3Api::DeviceType::DeviceTypeLowpriorityExitWOCnt

## Overview

This enumerator class enumerates the device types. The device type determines the method by which the device executes API functions.

## Enumerator documentation

Enumerator: wmx3Api::DeviceType::DeviceTypeNormal
Description: The normal device type. Most applications should use this device type.

Enumerator: wmx3Api::DeviceType::DeviceTypeLowPriority
Description: A device type in which API functions are executed at a lower priority and at a slower frequency.

Enumerator: wmx3Api::DeviceType::DeviceTypeExitWOCnt
Description: A device type that is ignored by the engine when checking for the number of remaining devices. Normal devices will prevent the engine from closing until the device is closed, but this type of device will not.

Enumerator: wmx3Api::DeviceType::DeviceTypeLowpriorityExitWOCnt
Description: A device type that has the characteristics of both DeviceTypeLowPriority and DeviceTypeExitWOCnt .
