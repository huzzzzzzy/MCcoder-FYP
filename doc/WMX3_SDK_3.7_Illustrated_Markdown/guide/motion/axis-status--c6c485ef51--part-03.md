# Axis Status

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Status > Axis Status
Scope: programming
Source: _w_m_x_d_o_c__s_t_a_t_u_s__a_x_i_s.html

## Axis Status

Part: 13/14

Home Paused
Variable Name: | homePaused
Type: | bool
Update Timing: | Cyclic

TRUE: Axis is paused while homing.

FALSE: Axis is not paused while homing.

Cmd Pos To Fb Pos Flag
Variable Name: | cmdPosToFbPosFlag
Type: | bool
Update Timing: | Cyclic

TRUE: Axis is executing a SetCommandPosToFeedbackPos operation.

FALSE: Axis is not executing a SetCommandPosToFeedbackPos operation.

Single Turn Counter
Variable Name: | singleTurnCounter
Type: | unsigned int
Update Timing: | Cyclic

If the axis is a single turn axis (if the Single Turn Mode parameter is set to TRUE), this status contains the number of single turn rotations since starting single turn mode. When the axis position exceeds the Single Turn Encoder Count and
loops back, this value increases by one. When the axis position goes below zero and loops back, this value decreases by one. This value itself loops around at 0 and 2^32-1 (for example, if this value decreases by 1 from 0, it becomes
2^32-1). This value is reset to 0 each time the Single Turn Encoder Count , Single Turn Mode , Gear Ratio Numerator , Gear Ratio Denominator , or Axis Polarity parameter is changed. This status contains 0 for non-single turn axes.

User Offset
Variable Name: | userOffset
Type: | double
Unit: | user unit
Update Timing: | Cyclic

This status contains the user offset. The user offset is an additional offset that is applied to the command and feedback position. It can be freely set when developing a customized User RTDLL.

User Offset Pos Cmd
Variable Name: | userOffsetPosCmd
Type: | double
Unit: | user unit
Update Timing: | Cyclic

This status contains the command position of the axis after applying the user offset.

User Offset Actual Pos
Variable Name: | userOffsetActualPos
Type: | double
Unit: | user unit
Update Timing: | Cyclic

This status contains the feedback position of the axis after applying the user offset.

User Velocity Offset
Variable Name: | userVelocityOffset
Type: | double
Unit: | user unit
Update Timing: | Cyclic

This status contains the user velocity offset. The user velocity offset is an additional offset that is applied to the command and feedback velocity. It can be freely set when developing a customized User RTDLL.

User Torque Offset
Variable Name: | userTorqueOffset
Type: | double
Unit: | user unit
Update Timing: | Cyclic

This status contains the user torque offset. The user torque offset is an additional offset that is applied to the command and feedback torque. It can be freely set when developing a customized User RTDLL.

Vibration Pos Min
Variable Name: | vibrationPosMin
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The status measures the minimum value of Actual Pos - Pos Cmd while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. Whenever a smaller value of Actual Pos - Pos Cmd is measured while the axis is stationary, this status updates to equal that value.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Pos Max
Variable Name: | vibrationPosMax
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The status measures the maximum value of Actual Pos - Pos Cmd while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. Whenever a larger value of Actual Pos - Pos Cmd is measured while the axis is stationary, this status updates to equal that value.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Pos Average
Variable Name: | vibrationPosAvg
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The status measures the average value of Actual Pos - Pos Cmd while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. On the cycles in which the axis is stationary, the average is updated with the new measured value of Actual Pos - Pos Cmd . The average is not affected by the value of Actual Pos - Pos Cmd while
the axis is not stationary.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Vel Min
Variable Name: | vibrationVelMin
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

The status measures the minimum value of Actual Velocity while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

## Axis Status

Part: 14/14

This status is 0 when the engine is started. Whenever a smaller value of Actual Velocity is measured while the axis is stationary, this status updates to equal that value.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Vel Max
Variable Name: | vibrationVelMax
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

The status measures the maximum value of Actual Velocity while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. Whenever a larger value of Actual Velocity is measured while the axis is stationary, this status updates to equal that value.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Vel Average
Variable Name: | vibrationVelAvg
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

The status measures the average value of Actual Velocity while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. On the cycles in which the axis is stationary, the average is updated with the new measured value of Actual Velocity . The average is not affected by the value of Actual Velocity while the axis
is not stationary.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Trq Min
Variable Name: | vibrationTrqMin
Type: | double
Unit: | %
Update Timing: | Cyclic

The status measures the minimum value of Actual Torque while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. Whenever a smaller value of Actual Torque is measured while the axis is stationary, this status updates to equal that value.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Trq Max
Variable Name: | vibrationTrqMax
Type: | double
Unit: | %
Update Timing: | Cyclic

The status measures the maximum value of Actual Torque while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. Whenever a larger value of Actual Torque is measured while the axis is stationary, this status updates to equal that value.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

Vibration Trq Average
Variable Name: | vibrationTrqAvg
Type: | double
Unit: | %
Update Timing: | Cyclic

The status measures the average value of Actual Torque while the axis is stationary.

The axis is considered to be stationary if the Op State of the axis is Idle or Sync , and the Delayed Pos Set signal has become TRUE at least once after the axis entered one of these operation states.

This status is 0 when the engine is started. On the cycles in which the axis is stationary, the average is updated with the new measured value of Actual Torque . The average is not affected by the value of Actual Torque while the axis is
not stationary.

This status is reset to 0 when the axis changes from non-stationary to stationary state. The ClearVibrationStatus function can also be called to reset this status to 0 on the next communication cycle.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_STAT\_CR\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_CR_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_CR_image0.PNG)

WMXDOC\_FUNC\_STAT\_CR\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_CR\_image1.PNG](../../illustrations/WMXDOC_FUNC_STAT_CR_image1.PNG)](../../illustrations/WMXDOC_FUNC_STAT_CR_image1.PNG)

WMXDOC\_FUNC\_STAT\_CR\_image1.PNG

[![WMXDOC\_FUNC\_STAT\_DPS\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_DPS_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_DPS_image0.PNG)

WMXDOC\_FUNC\_STAT\_DPS\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_ESM\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_ESM_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_ESM_image0.PNG)

WMXDOC\_FUNC\_STAT\_ESM\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_HD\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_HD_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_HD_image0.PNG)

WMXDOC\_FUNC\_STAT\_HD\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_HP\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_HP_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_HP_image0.PNG)

WMXDOC\_FUNC\_STAT\_HP\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_IP\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_IP_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_IP_image0.PNG)

WMXDOC\_FUNC\_STAT\_IP\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_MC\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_MC_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_MC_image0.PNG)

WMXDOC\_FUNC\_STAT\_MC\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_MC\_image1.PNG](../../illustrations/WMXDOC_FUNC_STAT_MC_image1.PNG)](../../illustrations/WMXDOC_FUNC_STAT_MC_image1.PNG)

WMXDOC\_FUNC\_STAT\_MC\_image1.PNG

[![WMXDOC\_FUNC\_STAT\_MP\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_MP_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_MP_image0.PNG)

WMXDOC\_FUNC\_STAT\_MP\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_PS\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_PS_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_PS_image0.PNG)

WMXDOC\_FUNC\_STAT\_PS\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_WFT\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_WFT_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_WFT_image0.PNG)

WMXDOC\_FUNC\_STAT\_WFT\_image0.PNG
