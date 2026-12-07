# wmx3Api::EngineState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::EngineState
- EngineState
- Idle
- Running
- Communicating
- Shutdown
- Unknown

Source pages:
- classwmx3_api_1_1_engine_state.html
- classwmx3_api_1_1_engine_state.html

Enum values:
- wmx3Api::EngineState::Idle
- wmx3Api::EngineState::Running
- wmx3Api::EngineState::Communicating
- wmx3Api::EngineState::Shutdown
- wmx3Api::EngineState::Unknown

## Overview

This enumerator class enumerates the states of the platform engine.

## Enumerator documentation

Enumerator: wmx3Api::EngineState::Idle
Description: The platform engine is idle (this state indicates that the platform engine is not running).

Enumerator: wmx3Api::EngineState::Running
Description: The platform engine is running, but communication with the network is stopped.

Enumerator: wmx3Api::EngineState::Communicating
Description: The platform engine is communicating with the network.

Enumerator: wmx3Api::EngineState::Shutdown
Description: The platform engine is shutting down.

Enumerator: wmx3Api::EngineState::Unknown
Description: Unknown engine state.
