# v3.3u1 to v3.3u2 Change Log (December 3, 2018)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Release Notes > v3.3u1 to v3.3u2 Change Log (December 3, 2018)
Scope: release_notes
Manual version: 3.6u1
Source: _w_m_x_d_o_c__r_e_l_e_a_s_e__n_o_t_e_s_3_3_2.html

## v3.3u1 to v3.3u2 Change Log (December 3, 2018)

Installer Changes

Changed the progress indicator lighting condition of WMX3 and the skipping condition of installation. Condition before change: WMX3 is installed. Condition after change: WMX3 of the same version as the installer is installed. Changed option
progress indicator lighting conditions and installation skipping conditions. Condition before change: One or more options are installed. Condition after change: One or more options are installed and the version of the installed option is
the same as that of the installer. However, if installer is launched with Runtime, RTX, WMX3, NIC driver installation completed, the optional installation screen will be skipped. Added license code download function. Added function to
change display language from UI. Added a function to display the following on the optional installation screen. Option installation state. If the option is already installed, version of the installed option. If the option is already
installed, version difference between the installed option and the installer. Added button to launch RTX "Activation and Configuration".

New Functions

Added library supported to C++Builder. Added sample code supported to C++Builder.

Specs Changes

Limited the SII, Register and Pdo operate data length to 8 bytes in EcConfigurator.

Bug Fixes

Fixed EcPlatform virtual serial initialization fail issue. Fixed EcConfigurator display issue of slave PDO physic and logical address.
