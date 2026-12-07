# wmx3Api::simuApi::SimuIoData

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api::simuApi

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
