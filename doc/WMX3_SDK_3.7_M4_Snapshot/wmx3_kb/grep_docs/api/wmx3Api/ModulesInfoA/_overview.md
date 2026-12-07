# wmx3Api::ModulesInfoA

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ModulesInfoA
- ModulesInfoA
- ModulesInfo
- engine
- numOfModule
- modules

Source pages:
- classwmx3_api_1_1_modules_info_a.html
- classwmx3_api_1_1_modules_info_a.html

Qualified members:
- wmx3Api::ModulesInfoA::engine :: EngineInfo engine
- wmx3Api::ModulesInfoA::numOfModule :: int numOfModule

## Overview

This class contains the information of the engine and all loaded modules.

## Data members

Data member: EngineInfo engine
Description: The information of the engine.

Data member: int numOfModule
Description: The number of modules that are loaded.

Data member: ModuleInfoA modules [ constants::moduleLen ]
Description: An array containing the information of each loaded module. The first numOfModule indices of this array contain the module information.
