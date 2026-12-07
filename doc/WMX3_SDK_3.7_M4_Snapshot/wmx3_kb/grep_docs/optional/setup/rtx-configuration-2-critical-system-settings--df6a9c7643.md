# RTX Configuration 2 - Critical System Settings

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Setup Guide > Real-time OS Configuration > WMX3 RTX Version > RTX Configuration 2 - Critical System Settings
Scope: auxiliary
Manual version: 3.6u1
Source: _w_m_x_d_o_c__r_t_o_s__c_o_n_f_i_g__r_t_x__o_s__s_e_t_t_i_n_g__c_r_i_t_i_c_a_l.html

## RTX Configuration 2 - Critical System Settings

The following settings must be applied for stable RTX operation.

## Disable Windows Memory Diagnostics

If you run RTX for an extended period on Windows 10 with Windows Memory Diagnostics enabled, a memory access violation may occur and trigger a blue screen, causing the PC to restart.

Windows Memory Diagnostics should be disabled to prevent Windows from unpredictably compressing or moving memory.

To disable Windows Memory Diagnostics, follow these steps.

Search for "Task Scheduler" from the Windows Start Menu and run it. In the left pane, expand Task Scheduler Library\Microsoft\Windows\MemoryDiagnostic. In the center pane, right-click the RunFullMemoryDiagnostic entry and select Disable.
Similarly, right-click the ProcessMemoryDiagnosticEvents entry and select Disable. Restart the PC.

For additional information, please refer to the following technical note of IntervalZero (the developer of RTX).

http://softservo.com/pub//RTX_Doc/RTX64/TechNote/Known_Issues_with_Windows_Memory_Allocation_and_Windows_Memory_Diagnostics.pdf

## Disable Windows Memory Diagnostics > Disable Hyper-V

When you start RTX on Windows 10 with Hyper-V enabled, a blue screen will occur and the PC will restart. Hyper-V must be disabled. Follow the steps below to disable Hyper-V.

Search for "Turn Windows features on or off" from the Windows Start Menu and run it. Uncheck "Hyper-V". Restart the PC.

For additional information, please refer to the following technical note of IntervalZero (the developer of RTX).

http://softservo.com/pub/RTX_Doc/RTX64/TechNote/A_Blue_Screen_Occurs_on_Windows_8.1_and_Windows_10_when_Hyper-V_is_Enabled.pdf

## Disable Windows Memory Diagnostics > Device Guard and Credential Guard

On Windows 10 Enterprise with Device Guard or Credential Guard enabled, issues may occur such as the RTX installer returning an error or a blue screen occurring when RTX is started. Device Guard and Credential Guard must be disabled.

Device Guard and Credential Guard are automatically disabled by disabling Hyper-V as described above.

For additional information, please refer to the following technical note of IntervalZero (the developer of RTX).

http://softservo.com/pub//RTX_Doc/RTX64/TechNote/RTX64_Compatibility_with_Microsoft_Security_Features.pdf

## Disable Windows Memory Diagnostics > Disable Fast Startup

If the RTX Startup Type is set to Automatic, the Windows Fast Startup option must be disabled.

To disable Fast Startup on Windows 10, select Power Options in the Control Panel. In the "Choose what the power buttons do" tab, click on "Change settings that are currently unavailable" and uncheck the "Turn on fast startup" option.

For additional information, please refer to the following technical note of IntervalZero (the developer of RTX).

https://help.intervalzero.com/product_help/RTX64/Content/PROJECTS/Control%20Panel/ChangeInternalSystemBehavior.htm

## Disable Windows Memory Diagnostics > Disable x2APIC mode

On Windows 10 with x2APIC mode enabled, issues may occur such as the RTX subsystem cannot boot.

To disable x2APIC mode on Windows 10, go to the BIOS settings screen and select the setting related to x2APIC mode and set it to disabled.

For additional information to go to the BIOS settings screen, please refer to the manual of the PC.

## Disable Windows Memory Diagnostics > Disable Intel Virtualization Technology and VT-d

It is recommended to disable Intel Virtualization Technology and VT-d from the BIOS if the CPU supports Intel Virtualization Technology.

If Intel Virtualization Technology or VT-d is enabled, RTX Subsystem may not start and other problems may occur.

To disable Intel Virtualization Technology on Windows10, go to the BIOS settings screen and select the setting related to Intel Virtualization Technology and set it to disabled.

## Disable Windows Memory Diagnostics > Disable Automatic Windows Update

Windows Update for PCs with RTX installed must be managed.

This is because Windows Update may cause incompatibility between RTX and Windows.

Be sure to disable automatic Windows Update and check the compatibility of RTX with Windows before installing RTX according to the following page.

RTX Configuration 4 - Management of Windows Updates

Please contact us for information on how to obtain RTX update versions that are not bundled with the product.

For additional information, please refer to the following technical note of IntervalZero (the developer of RTX).

http://softservo.com/pub/RTX_Doc/RTX64/TechNote/RTX64VMini.sys_File_is_Removed_on_Upgrade_of_Winodws10.pdf

http://softservo.com/pub/RTX_Doc/RTX64/TechNote/Known_Issues_where_RTX64_Runtime_Corruption_occurs_when_Windows_10_Updates_are_Applied.pdf

Other Unsupported Windows Features

For information regarding other Windows features that are not supported by RTX, please refer to the technical note of IntervalZero (the developer of RTX).

http://softservo.com/pub//RTX_Doc/RTX64/TechNote/RTX64_Compatibility_with_Microsoft_Security_Features.pdf
