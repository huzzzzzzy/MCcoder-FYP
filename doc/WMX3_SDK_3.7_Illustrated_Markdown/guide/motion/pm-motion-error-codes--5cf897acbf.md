# PM Motion Error Codes

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Error Codes > PM Motion Error Codes
Scope: programming
Source: _w_m_x_d_o_c__e_r_r_c_o_d_e__p_m_m_o_t_i_o_n.html

## PM Motion Error Codes

PM Motion error codes are defined in the PMMotionErrorCode class. Functions in the PMMotion , PMAxisControl , PMAxisMotion , PMAxisHome , PMAxisVelocity , or PMAxisTorque class may return these errors.

Error | Code (Decimal) | Code (Hex) | Description | Resolution
PMErrorCode | 102400 | 0x19000 | General PM motion error. | Check for any issues which may cause a PM motion error.
AxisIsOffline | 102401 | 0x19001 | Axis is offline. | Verify that the axis is online.
AxisIsNotServoOn | 102402 | 0x19002 | Axis is not servo on. | Verify that the axis servo is on.
AxisIsInUse | 102403 | 0x19003 | Axis is in use for other operation. | Verify that the axis is not executing another operation.
PPModeNotSupported | 102404 | 0x19004 | PP mode is not supported by this axis. | Verify that the axis supports PP mode.
PVModeNotSupported | 102405 | 0x19005 | PV mode is not supported by this axis. | Verify that the axis supports PV mode.
TQModeNotSupported | 102406 | 0x19006 | TQ mode is not supported by this axis. | Verify that the axis supports TQ mode.
HMModeNotSupported | 102407 | 0x19007 | HM mode is not supported by this axis. | Verify that the axis supports HM mode.
InvalidProfileSetting | 102408 | 0x19008 | Invalid profile setting. | Verify that the profile settings are correct.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
