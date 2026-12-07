# v3.3u4 to v3.3u5 Change Log (April 25, 2019)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Release Notes > v3.3u4 to v3.3u5 Change Log (April 25, 2019)
Scope: release_notes
Manual version: 3.6u1
Source: _w_m_x_d_o_c__r_e_l_e_a_s_e__n_o_t_e_s_3_3_5.html

## v3.3u4 to v3.3u5 Change Log (April 25, 2019)

New Functions

Added ServoOnFollowingError parameter for preventing the servo from turning on while the following error is greater than this value. This parameter is ignored if set to 0.

Bug Fixes

Fixed issue in which the SetCommandPos and SetFeedbackPos functions did not change the command position or feedback position when called while the servo is off, after v3.3u4. Fixed issue on the display on EcConfigurator.

Python API Changes

Fixed issue that was returning an incorrect tuple, if the return value of the GetDeviceID function is not normal. Fixed issue that GetModuleInfo function and GetModulesInfo function do not work properly. Fixed issue where the following
functions do not work even if they are called as described in the manual: SetLimitParam SetMotionParam GetMaxTrqLimit GetPositiveTrqLimit GetNegativeTrqLimit Fixed issue that the following functions do not work: GetMBit GetWatch
GetStatus(Only ApiBuffer class)

Sample Code Changes

Fixed issue that VS2015 / VS2017's CompensationMotion sample could not be loaded in the solution file that opens the v3.3u4 C ++ sample project. Fixed the problem that execution of SetHomeParam function just before calling StartHome
function fails in the sample code that executes origin return in initialization process.
