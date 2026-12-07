# Supported OS

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Support Specifications > WMX3 RTX Version > Supported OS
Scope: auxiliary
Manual version: 3.6u1
Source: _w_m_x_d_o_c__s_u_p_p_o_r_t__s_p_e_c__r_t_x__o_s.html

## Supported OS

WMX3 RTX Version supports the following versions of Windows.

The list includes three support status:

Notation | Condition
◎ | Supported and recommended
〇 | Supported
× | Not supported

## 64-bit OS

OS Edition | RTX 3.x | RTX 4.x | Remarks
Windows 7 (all editions) | × | × | WMX3 has not been tested on Windows 7.
Windows 8 (all editions) | × | × | WMX3 has not been tested on Windows 8.
Windows 10 Pro | 〇 | 〇
Windows 10 Enterprise / IoT Enterprise | 〇 | 〇
Windows 10 Enterprise / IoT Enterprise (LTSC,LTSB) | ◎ | ◎ | Long-Term Servicing Channel (LTSC, formerly LTSB) is available for this edition, which is a Release channel that does not include feature updates in Windows Update, thereby it can
reduce the impact of feature updates on RTX.
Windows 10 Other Editions | × | × | Windows Update Management by Group Policy is not possible.
Windows 11 Pro | × | 〇
Windows 11 Enterprise / IoT Enterprise | × | 〇
Windows 11 Enterprise / IoT Enterprise (LTSC,LTSB) | × | ◎ | Long-Term Servicing Channel (LTSC, formerly LTSB) is available for this edition, which is a Release channel that does not include feature updates in Windows Update, thereby it can
reduce the impact of feature updates on RTX.
Windows 11 Other Editions | × | × | Windows Update Management by Group Policy is not possible.

Depending on the Windows updates installed, RTX may be incompatible. Please also refer to the following page. RTX Configuration 4 - Management of Windows Updates

## 64-bit OS > 32-bit OS

This product version does not support use in a 32-bit environment.

The x86 library included with WMX3 for 64-bit OS is for 32-bit applications running on the WOW64 (Windows 32-bit On Windows 64-bit).

WMX3 can be used in a 32-bit environment by using WMX3 3.4u5 or earlier. For additional information, please contact us.
