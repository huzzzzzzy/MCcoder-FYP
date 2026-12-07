# Function Calls to blocking

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: General Programming Guideline > Function Calls with Specific Properties > Function Calls to blocking
Scope: programming
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__b_l_k.html

## Function Calls to blocking

Most functions in the WMX3 library are non-blocking, meaning that they will finish execution and return processing to the calling thread within a few microseconds or less.

However, some functions or conditions will cause functions to block for a length of time up to one communication cycle or more. The causes of these delays and potential workarounds are discussed in this page.

## Function Calls During Interrupt Processing

The WMX3 engine processes the interrupt (see Functions Calls affected by Interrupts ) every cyclic period ( Cycle Time Milliseconds ) to communicate with the servo network. If a WMX3 library function is called while the engine is processing
the interrupt, or if the interrupt occurs before the function completes, the execution of the function will be delayed until the interrupt finishes.

The time taken to process the interrupt is affected by the speed of the CPU, the number of axes in the network, and the function that is currently executed by the axes.

Certain functions do not need to communicate with the engine, and will execute with no delay even if the function is called while the WMX3 engine is processing the interrupt. These functions include:

ErrorToString (of every module) GetLibVersion (of every module) WMX3Api::GetIMDllVersion CoreMotion::GetStatus IO::SetOutBitEx IO::SetOutByteEx IO::SetOutBytesEx IO::SetOutBitsEx IO::SetOutAnalogDataCharEx IO::SetOutAnalogDataUCharEx
IO::SetOutAnalogDataShortEx IO::SetOutAnalogDataUShortEx IO::SetOutAnalogDataIntEx IO::SetOutAnalogDataUIntEx IO::GetInBitEx IO::GetInByteEx IO::GetInBytesEx IO::GetInAnalogDataCharEx IO::GetInAnalogDataUCharEx IO::GetInAnalogDataShortEx
IO::GetInAnalogDataUShortEx IO::GetInAnalogDataIntEx IO::GetInAnalogDataUIntEx IO::GetOutBitEx IO::GetOutByteEx IO::GetOutBytesEx IO::GetOutAnalogDataCharEx IO::GetOutAnalogDataUCharEx IO::GetOutAnalogDataShortEx
IO::GetOutAnalogDataUShortEx IO::GetOutAnalogDataIntEx IO::GetOutAnalogDataUIntEx

Another method of avoiding this delay is to assign more than one CPU core to the RTX operating system using the affinityMask argument of the function that starts the WMX3 engine ( CreateDevice , StartEngine , or RestartEngine ). This allows
the second core to execute a function call even while the first core processes the interrupt. This requires an RTX license that supports two or more cores.

## Function Calls During Interrupt Processing > "Wait Until Motion Start" Parameter

If the Wait Until Motion Start parameter is set to TRUE, most motion functions will block and not return until the end of the next interrupt. This allows the user to not check if the motion has started before executing an override motion
function from the same thread.

If this parameter is set to FALSE, or if the override motion command will be called from a different thread, the Command Ready status must be checked before calling the override motion function. If the override motion function is called
before the first interrupt after the motion starts, the StartingPreviousCommand error will be returned. For example, if Cycle Time Milliseconds is 1ms, then calling StartPos and then calling StartPos again before 1ms elapses can cause this
error to be returned.

The Wait Until Motion Start parameter is set to TRUE by default, but can be changed using SetParam or any other function that sets this parameter.

The following functions are affected by this parameter.

Motion::StartPos Motion::StartMov Motion::StartLinearIntplPos Motion::StartLinearIntplMov Motion::StartCircularIntplPos Motion::StartCircularIntplMov Motion::StartHelicalIntplPos Motion::StartHelicalIntplMov Motion::StartJog
Motion::StartPosToJog Motion::StartMovToJog Motion::Stop Motion::ExecQuickStop Motion::ExecTimedStop Motion::Pause Motion::Resume Motion::OverridePos Motion::OverrideMov Motion::OverrideVel Motion::OverrideAcc Motion::OverrideDec
Motion::OverrideJerkAcc Motion::OverrideJerkDec Motion::OverrideProfile Motion::StopJogAtPos Velocity::StartVel Velocity::Stop Velocity::ExecQuickStop Velocity::StartPosToVel Torque::StartTrq Torque::StartRampTimeTrq
Torque::StartRampRateTrq Torque::StartPosToTrq Torque::StartVelToTrq Home::SetCommandPos Home::SetFeedbackPos Home::SetCommandPosToFeedbackPos Sync::SetSyncMasterSlave Sync::SetSyncCombine Sync::SetSyncGearRatio (when starting a new sync
control) AdvMotion::StartCSplinePos AdvMotion::StartCSplineMov AdvMotion::StartCBSplinePos AdvMotion::StartCBSplineMov Motion::StartPVT Motion::StartPT Motion::StartVT Motion::StartAT AdvMotion::StartPathIntplPos
AdvMotion::StartPathIntplMov AdvMotion::StartPathIntpl3DPos AdvMotion::StartPathIntpl3DMov AdvMotion::StartPathIntplWithRotation AdvMotion::StartPathIntplLookahead AdvMotion::StartCoordinatedPos AdvMotion::StartTwoLinkLinearPos
AdvMotion::StartTwoLinkLinearMov AdvMotion::StartTwoLinkRotaryPos AdvMotion::StartTwoLinkRotaryMov AdvMotion::StartTwoLinkUntetheredLinearPos AdvMotion::StartTwoLinkUntetheredLinearMov AdvMotion::StartTwoLinkUntetheredRotaryPos
AdvMotion::StartTwoLinkUntetheredRotaryMov

## Function Calls During Interrupt Processing > Functions That Block Until the End of the Next Interrupt

The following functions will block and not return until the end of the next interrupt.

Compensation::SetPitchErrorCompensation Compensation::EnablePitchErrorCompensation Compensation::Set2DPitchErrorCompensation Compensation::Enable2DPitchErrorCompensation

## Function Calls During Interrupt Processing > Wait Functions

The Wait functions in the CoreMotion module will intentionally block and not return until the specified condition is satisfied. The thread executing the function will be suspended until the condition is satisfied.

## Function Calls During Interrupt Processing > Path Interpolation with Look Ahead

Path interpolation with look ahead will require heavy processing time, especially if the number of points is very large. The AddPathIntplWithRotationCommand function may block for a long time (potentially hundreds of milliseconds or
multiple seconds depending on the number of points) before returning.

## Function Calls During Interrupt Processing > RemoveEvent and ClearAllEvent

The RemoveEvent and ClearAllEvent functions will block execution until the next interrupt finishes. The specified events are removed during the interrupt. If communication is stopped and events are not being processed, these functions are
non-blocking and will remove the specified events immediately.

## Function Calls During Interrupt Processing > ApiBuffer Mode Change Functions

The following mode change functions from the ApiBuffer module will block until the mode change completes (typically 1ms) or the mode change request times out (50ms).

Execute Halt Clear Rewind ExecuteMultipleChannel HaltMultipleChannel ClearMultipleChannel RewindMultipleChannel

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
