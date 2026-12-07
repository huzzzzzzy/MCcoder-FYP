# v3.3 to v3.3u1 Change Log (November 12, 2018)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Release Notes > v3.3 to v3.3u1 Change Log (November 12, 2018)
Scope: release_notes
Manual version: 3.6u1
Source: _w_m_x_d_o_c__r_e_l_e_a_s_e__n_o_t_e_s_3_3_1.html

## v3.3 to v3.3u1 Change Log (November 12, 2018)

New Functions

The display language of the installer wizard corresponds to English, Japanese, Chinese and Korean. Added Absolute Encoder Mode and Absolute Encoder Home Offset parameters. Added CompletedTime to the Event function input event.

Specs Changes

Changed the default value of the Round Position Command After Homing parameter from 1 to 0. Changed the maximum event size to 512.

Bug Fixes

Fixed URL parameter for transition to registration page after selection of "WebSite" button in installation wizard. Fixed the issue that incorrect computer id is generated for some special dongles. Fixed issue in which the ResourceInUse
error was returned when executing path interpolation with look ahead from more than one device. Fixed a bug that the following 6 kinds of input events can not be set with C # Event function. NandIOBit NorIOBit XnorIOBit NandMBit NorMBit
XnorMBit Fixed a problem that the deleted event may operate with the Event function.
