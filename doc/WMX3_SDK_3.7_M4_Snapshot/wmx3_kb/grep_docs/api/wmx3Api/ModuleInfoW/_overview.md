# wmx3Api::ModuleInfoW

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ModuleInfoW
- ModuleInfoW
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
- classwmx3_api_1_1_module_info_w.html
- classwmx3_api_1_1_module_info_w.html

Qualified members:
- wmx3Api::ModuleInfoW::suspend :: unsigned char suspend
- wmx3Api::ModuleInfoW::type :: ModuleType::T type
- wmx3Api::ModuleInfoW::id :: int id
- wmx3Api::ModuleInfoW::slot :: int slot
- wmx3Api::ModuleInfoW::majorVersion :: int majorVersion
- wmx3Api::ModuleInfoW::minorVersion :: int minorVersion
- wmx3Api::ModuleInfoW::revisionVersion :: int revisionVersion
- wmx3Api::ModuleInfoW::fixVersion :: int fixVersion
- wmx3Api::ModuleInfoW::memory :: int memory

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

Data member: wchar_t fileName [ constants::moduleFileNameLen ]
Description: The file name of the module.

Data member: wchar_t moduleName [ constants::moduleNameLen ]
Description: The name of the module.

Data member: wchar_t moduleDesc [ constants::moduleDescLen ]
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
