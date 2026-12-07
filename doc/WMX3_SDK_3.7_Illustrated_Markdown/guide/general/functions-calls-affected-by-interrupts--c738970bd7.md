# Functions Calls affected by Interrupts

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: General Programming Guideline > Function Calls with Specific Properties > Functions Calls affected by Interrupts
Scope: programming
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__i_p_t.html

## Functions Calls affected by Interrupts

Interrupts (cyclic handlers) are executed cyclically to communicate with the servo network. Multi-Cycle refers to operation in which there are multiple interrupts communicating with multiple servo networks.

Interrupts routines are executed cyclically to read the feedback from and send the command to the servo network. Up to maxInterrupts interrupts may be defined to control multiple servo networks from the same master controller.

To use multiple interrupts, the NumOfMaster and NumOfInterrupt parameters in the Module.ini file must be configured appropriately. See Module.ini for additional information.

Interrupt of an Axis

Every axis is assigned to one interrupt. The command and feedback of an axis is updated during the interrupt routine.

Interrupt of a Device

Every device (created by the CreateDevice function) is also associated with an interrupt. However, only a small subset of functions are affected by the interrupt associated with the device. Apart from these functions, the interrupt
associated with the device has no effect on the operation of the device. For example, most motion commands may be executed from any device, even if the device and commanded axes are associated with different interrupts. The SetInterruptId
function is used to change the interrupt associated with a device.

The following sections summarize the functions of each module that are affected by the interrupt associated with the commanded axis or the calling device.

## AdvMotion

Functions Affected by the Interrupt of the Axis

The following sync and interpolation functions return the InterruptMismatch error if not all specified axes belong to the same interrupt.

StartECAM SetConstantLinearVel StartCSplinePos StartCSplineMov StartCBSplinePos StartCBSplineMov StartPathIntplPos StartPathIntplMov StartPathIntpl3DPos StartPathIntpl3DMov SetPathIntplWithRotationConfiguration
SetPathIntplLookaheadConfiguration StartPathIntplLookahead StartCoordinatedPos(CoordinatedPosCommand *pPosCommand) StartCoordinatedPos(unsigned int numCommands, CoordinatedPosCommand *pPosCommand) (*Two axes may belong to different
interrupts as long as they are not in the same coordinated position command.) StartCoordinatedPos(CoordinatedJerkRatioPosCommand *pPosCommand) SimulatePosAtTime SimulateTimeAtPos SimulateTimeAtDist

## AdvMotion > ApiBuffer

Functions Affected by the Interrupt of the Device

Each API buffer channel is associated with an interrupt. When the Execute function is called, the specified channel becomes associated with the interrupt of the device calling the function. The following is processed by the cyclic routine
of the associated interrupt.

Evaluation of wait conditions. Detection of watch errors. Execution of watch error routines.

## AdvMotion > Compensation

Functions Affected by the Interrupt of the Axis

The following compensation functions return the InterruptMismatch error if not all specified axes belong to the same interrupt.

Set2DPitchErrorCompensation

## AdvMotion > CoreMotion

Functions Affected by the Interrupt of the Axis

The following sync and interpolation functions return the InterruptMismatch error if not all specified axes belong to the same interrupt.

SetSyncMasterSlave SetSyncCombine SetSyncGearRatio(int masterAxis, int slaveAxis, double gearRatio, Profile *pProfile) StartPVT(PVTIntplCommand *pPVTCommand) StartLinearIntplPos StartLinearIntplMov StartCircularIntplPos
StartCircularIntplMov StartHelicalIntplPos StartHelicalIntplMov SimulateLinearIntplPos SimulatePosAtTime(SimulateLinearIntplCommand *pSimulateLinearIntplCommand, double timeMilliseconds, double *pPosArray, double *pMoveDistance, double
*pRemainDistance, double *pTotalDistance) SimulateTimeAtDist(SimulateLinearIntplCommand *pSimulateLinearIntplCommand, double specificDistance, double *pMoveTimeMilliseconds, double *pRemainTimeMilliseconds, double *pTotalTimeMilliseconds)

Functions Affected by the Interrupt of the Device

The following Wait functions are synchronized to the interrupt of the device calling the function. These functions return at the timing immediately after the cyclic handler routine of the cycle that the Wait condition is satisfied.

Motion::Wait(int axis) Motion::Wait(AxisSelection *pAxisSelection) Motion::Wait(WaitCondition *pWaitCondition) Motion::Wait(int axis, unsigned int waitTimeMilliseconds) Motion::Wait(AxisSelection *pAxisSelection, unsigned int
waitTimeMilliseconds) Motion::Wait(WaitCondition *pWaitCondition, unsigned int waitTimeMilliseconds)

Other Functions Affected by Interrupts

Flight recorders are processed separately for each interrupt. "_ipt[n]" (n = interrupt id) is appended to the end of flight recorder files.

Cyclic statuses obtained with GetStatus are updated at the end of the cyclic routine of every interrupt.

The cycleTimeMilliseconds and cycleCounter statuses are returned for each interrupt.

## AdvMotion > Event

Functions Affected by the Interrupt of the Device

Events with conditions related to the state of an axis are handled in the cyclic routine of the interrupt that the axis belongs to. Other events are handled in the cyclic routine of interrupt 0.

Software touch probe processing is synchronized to the cyclic routine of the interrupt of the axis to latch the position data. When changing a software touch probe channel between axes with different interrupts, the software touch probe
channel must first be disabled.

Position synchronous output processing is synchronized to the cyclic routine of the interrupt of the axis whose position is referenced.

Planned velocity override processing is synchronized to the cyclic routine of the interrupt of the axis whose velocity is overridden.

## AdvMotion > IO

Functions Affected by the Interrupt of the Device

Each output byte may be configured to set an initial output state when communication is started. When the initial output state is configured for an output byte, that output byte becomes associated with an interrupt. The initial output state
is applied when the associated interrupt starts communication with its servo network.

The following functions that set the initial output will associate the output byte with the interrupt of the device calling the function.

SetInitialOutByte SetInitialOutBytes

The following functions obtain the ID of the interrupt that is associated with each output byte.

GetInitialOutByteInterruptId GetInitialOutBytesInterruptId

## AdvMotion > Log

Functions Affected by the Interrupt of the Axis

The following log functions return the InterruptMismatch error if not all specified axes belong to the same interrupt.

SetLog SetMemoryLog

Functions Affected by the Interrupt of the Device

The following functions reference the interrupt of the device calling the function if the log channel is not collecting any axis data. The log data will be collected at the frequency of the interrupt. If the log channel is collecting data
for one or more axes, the log data will be collected at the frequency of the interrupt of these axes.

StartLog StartMemoryLog

While the log channel is not configured yet, the following functions reference the interrupt of the device calling the function to obtain the cycle time.

GetLogStatus GetMemoryLogStatus

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
