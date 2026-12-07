# wmx3Api::CoreMotionEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventOutput
- CoreMotionEventOutput
- StopSingleAxis
- StartSinglePos
- StartSingleMov
- StartMultiplePos
- StartMultipleMov
- LinearIntplPos
- LinearIntplMov
- ExecQuickStopSingleAxis
- OverrideVelSingleAxis
- ExecEStop
- TriggerFlightRecorder
- ResetFlightRecorder
- outputFunction
- output

Source pages:
- classwmx3_api_1_1_core_motion_event_output.html
- classwmx3_api_1_1_core_motion_event_output.html
- classwmx3_api_1_1_core_motion_event_output.html

Qualified members:
- wmx3Api::CoreMotionEventOutput::outputFunction :: CoreMotionEventOutputType outputFunction

Enum values:
- wmx3Api::CoreMotionEventOutput::StopSingleAxis
- wmx3Api::CoreMotionEventOutput::StartSinglePos
- wmx3Api::CoreMotionEventOutput::StartSingleMov
- wmx3Api::CoreMotionEventOutput::StartMultiplePos
- wmx3Api::CoreMotionEventOutput::StartMultipleMov
- wmx3Api::CoreMotionEventOutput::LinearIntplPos
- wmx3Api::CoreMotionEventOutput::LinearIntplMov
- wmx3Api::CoreMotionEventOutput::ExecQuickStopSingleAxis
- wmx3Api::CoreMotionEventOutput::OverrideVelSingleAxis
- wmx3Api::CoreMotionEventOutput::ExecEStop
- wmx3Api::CoreMotionEventOutput::TriggerFlightRecorder
- wmx3Api::CoreMotionEventOutput::ResetFlightRecorder

## Overview

This class defines event output functions that can be processed by the CoreMotion module. Also see Core Motion Outputs .

Inheritance diagram for CoreMotionEventOutput:

Nested types:
- OutputFunctionArguments

## Data members

Data member: union OutputFunctionArguments
Description: This union defines the structs containing arguments for each output function. More...

Data member: CoreMotionEventOutputType outputFunction
Description: Specifies the event output function.

Data member: union wmx3Api::CoreMotionEventOutput::OutputFunctionArguments output
Description: Specifies the arguments for the event output function.

## Enumerator documentation

Enumerator: wmx3Api::CoreMotionEventOutput::StopSingleAxis
Description: This output function stops the motion of a single axis. This function can operate on axes in Position mode and Velocity mode. The parameters for this output function are specified in the StopSingleAxis structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::StartSinglePos
Description: This output function starts an absolute position motion for a single axis. The parameters for this output function are specified in the StartSinglePos structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::StartSingleMov
Description: This output function starts a relative position motion for a single axis. The parameters for this output function are specified in the StartSingleMov structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::StartMultiplePos
Description: This output function starts absolute position motions for multiple axes. The parameters for this output function are specified in the StartMultiplePos structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::StartMultipleMov
Description: This output function starts relative position motions for multiple axes. The parameters for this output function are specified in the StartMultipleMov structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::LinearIntplPos
Description: This output function starts an absolute linear interpolation motion. The parameters for this output function are specified in the LinearIntplPos structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::LinearIntplMov
Description: This output function starts a relative linear interpolation motion. The parameters for this output function are specified in the LinearIntplMov structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::ExecQuickStopSingleAxis
Description: This output function stops the motion of a single axis using the quick stop deceleration ( Quick Stop Dec ). The parameters for this output function are specified in the ExecQuickStopSingleAxis structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::OverrideVelSingleAxis
Description: This output function overrides the velocity of a single axis executing motion. The parameters for this output function are specified in the OverrideVelSingleAxis structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::ExecEStop
Description: This output function executes an emergency stop. The parameters for this output function are specified in the ExecEStop structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::TriggerFlightRecorder
Description: This output function triggers the flight recorder to write the flight recorder data to file. The parameters for this output function are specified in the TriggerFlightRecorder structure of output .

Enumerator: wmx3Api::CoreMotionEventOutput::ResetFlightRecorder
Description: This output function resets the flight recorder so that it may be triggered again. The parameters for this output function are specified in the ResetFlightRecorder structure of output .

## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
