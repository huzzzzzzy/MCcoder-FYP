# v3.4u1 to v3.4u2 Change Log (March 5, 2020)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Release Notes > v3.4u1 to v3.4u2 Change Log (March 5, 2020)
Scope: release_notes
Manual version: 3.6u1
Source: _w_m_x_d_o_c__r_e_l_e_a_s_e__n_o_t_e_s_3_4_2.html

## v3.4u1 to v3.4u2 Change Log (March 5, 2020)

Utility and Installer Changes

The installer will show a warning dialog and then start the RTX installer automatically if the following Windows Updates are not installed to the PC: WMX3 64-bit version and Windows 7 : KB3033929, KB2921916 WMX3 32-bit version and Windows 7
: KB3033929 Fixed issue in which part of the installer language file was corrupted from v3.4u1. In EcConfigurator, if the Alias checkbox in the ENI Editor Tab is checked, an ENI file with alias could be read. In EcConfigurator, added three
buttons to the Advanced Funcs. Tab in order to copy SDO, PDO, Register Read Info (e.g.Index, subindex, size, value, Address, Length...) to SDO, PDO, Register Write Info. Fixed issue of module detection function of EcConfigurator. Fixed
issue in which an exception occured when a Integrated IO Slave's Module List is added in the EcConfigurator ENI Editor Tab. Fixed issue for WMX3 Console utility in which logging could not be started if the IO or UserMemory module is not
loaded.

New Functions

Added RecordWindowsUpdates and CompareWindowsUpdates functions for detecting changes to the Windows Updates that are installed to the system. This can be used to warn the user to verify that new Windows Updates are compatible with the real
time operating system. Added "Prevent Catch Up Motion" option to Pitch Error Compensation and 2D Pitch Error Compensation. Enabling this option will prevent the encoder command position from changing when starting pitch error compensation.
Added accumulatedEncoderFeedback CoreMotion status. This is a 64-bit integer accumulated encoder feedback value in pulses. Added enableTolerance and tolerance parameters to EqualPos, EqualVelocity, and EqualTrq events and trigger motion
events. These parameters can be used to change the tolerance for detecting equality of position, velocity, or torque. Added enableUnsigned parameter to EqualVelocity, GreaterVelocity, LessVelocity, EqualTrq, GreaterTrq, and LessTrq events
and trigger motion events. This parameter can be used to specify the velocity or torque as an unsigned value. Added MotionStartedOverrideReady wait condition type and API buffer condition type. This condition evaluates in the same way as
MotionStarted, except it also waits until the axis is in an override ready state. The difference from MotionStarted is that for linear and circular interpolation overrides, this wait condition type waits until the smoothing or blending
segment is finished. Npcap is supported for Windows version (non real time OS version) EcPlatform. Added home offset support for HM mode.

Specs Changes

Changed error when SetLog, SetIOLog, SetIOLogFormat, SetMLog, and SetMLogFormat functions are called as follows: Error when the function is called while the required modules are not loaded changed from ArgumentIsNull to
DataSourceModuleNotLoaded. Error when the function is called with an invalid module ID changed from LengthOutOfRange to ModuleIDOutOfRange PMMotion API functions have been reorganized.

Bug Fixes

Fixed issue in which the MotionStarted API buffer condition type did not wait for the motion to start if the motion is an override triggered motion. Fixed issue in which the MotionStarted and MotionStartedOverrideReady wait condition and
API buffer condition types did not wait for the motion to start if the motion is a FastBlending or Blending type linear interpolation override triggered motion. Fixed issue for FastBlending linear interpolation override in which if the Stop
function is called before the override profile is generated (this can occur if the linear interpolation override is a trigger motion and the Stop function is called before the trigger condition is satisfied), the axes remained in the Stop
operation state after stopping. Added check to prevent motion for StartPos when the distance to the specified position is the maximum value of 2^38 user units or more. Fixed typo in module descriptions returned by GetModuleInfo. Fixed issue
in which servo had to be turned on twice for servo on when servoOnFollowingError occurred. Fixed issue in which the halt state was reset when the servo is turned on, which could cause axes in PV and TQ mode to start to move. Fixed issue for
the Windows version (non real time OS version) in which the communication stopped updating after extended continuous operation. Fixed issue for ConfigureNIC for the Windows version (non real time OS version) in which the WMX3 definition
file (WinTcpIp.ini) sometimes did not generate correctly.

Sample Code Changes

Fixed issue in which the 32-bit build configuration was incorrect for the MotorStop.sln solution file.
