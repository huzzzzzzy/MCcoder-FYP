# wmx3Api::ApiLogOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiLogOptions
- ApiLogOptions
- sizePerFile
- deviceExcluded
- moduleExcluded
- moduleResp

Source pages:
- classwmx3_api_1_1_api_log_options.html
- classwmx3_api_1_1_api_log_options.html

Qualified members:
- wmx3Api::ApiLogOptions::sizePerFile :: unsigned int sizePerFile

## Overview

This class contains API log options.

## Data members

Data member: unsigned int sizePerFile
Description: The maximum size of an API log file in bytes.

Data member: bool deviceExcluded [ constants::maxDevices ]
Description: An array that specifies which devices to exclude from API log collection.

Data member: bool moduleExcluded [ constants::moduleLen ]
Description: An array that specifies which modules to exclude from API log collection.

Data member: bool moduleResp [ constants::moduleLen ]
Description: An array that specifies which modules to collect the response of API function calls.
