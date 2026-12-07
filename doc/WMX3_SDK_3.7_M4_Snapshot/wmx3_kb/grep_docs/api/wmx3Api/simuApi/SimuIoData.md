# wmx3Api::simuApi::SimuIoData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::simuApi
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::SimuIoData
- SimuIoData
- inputFlag
- input

Source pages:
- classwmx3_api_1_1simu_api_1_1_simu_io_data.html
- classwmx3_api_1_1simu_api_1_1_simu_io_data.html

## Overview

This class describes the simulator IO data.

## Data members

Data member: unsigned char inputFlag [ wmx3Api::constants::maxIoInSize ]
Description: 1 if the value of corresponding bit in input is set and 0 otherwise.

Data member: unsigned char input [ wmx3Api::constants::maxIoInSize ]
Description: 1 if the corresponding bit of input is on and 0 otherwise.
