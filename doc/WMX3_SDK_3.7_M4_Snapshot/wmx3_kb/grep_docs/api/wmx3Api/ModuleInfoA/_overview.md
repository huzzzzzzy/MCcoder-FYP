# wmx3Api::ModuleInfoA

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ModuleInfoA
- ModuleInfoA
- ModuleInfo
- suspend
- type
- id
- slot
- fileName
- moduleName
- moduleDesc
- majorVersion
- minorVersion
- revisionVersion
- fixVersion
- memory

Source pages:
- classwmx3_api_1_1_module_info_a.html
- classwmx3_api_1_1_module_info_a.html

Qualified members:
- wmx3Api::ModuleInfoA::suspend :: unsigned char suspend
- wmx3Api::ModuleInfoA::type :: ModuleType::T type
- wmx3Api::ModuleInfoA::id :: int id
- wmx3Api::ModuleInfoA::slot :: int slot
- wmx3Api::ModuleInfoA::majorVersion :: int majorVersion
- wmx3Api::ModuleInfoA::minorVersion :: int minorVersion
- wmx3Api::ModuleInfoA::revisionVersion :: int revisionVersion
- wmx3Api::ModuleInfoA::fixVersion :: int fixVersion
- wmx3Api::ModuleInfoA::memory :: int memory

## Overview

This class contains the information of a module.

## Data members

Data member: unsigned char suspend
Description: Flag indicating whether the module is in suspended state.

Data member: ModuleType::T type
Description: The type of the module.

Data member: int id
Description: The id number of the module. This number is unique to each type of module.

Data member: int slot
Description: The slot number of the module. This number is assigned to each module in the order that they are loaded.

Data member: char fileName [ constants::moduleFileNameLen ]
Description: The file name of the module.

Data member: char moduleName [ constants::moduleNameLen ]
Description: The name of the module.

Data member: char moduleDesc [ constants::moduleDescLen ]
Description: A description of the module.

Data member: int majorVersion
Description: The major version number of the module.

Data member: int minorVersion
Description: The minor version number of the module.

Data member: int revisionVersion
Description: The revision version number of the module.

Data member: int fixVersion
Description: The fix version number of module.

Data member: int memory
Description: The amount of memory occupied by the module.
