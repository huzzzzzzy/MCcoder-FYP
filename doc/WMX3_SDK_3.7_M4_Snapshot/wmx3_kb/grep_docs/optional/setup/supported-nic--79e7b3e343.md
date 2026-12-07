# Supported NIC

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Support Specifications > WMX3 RTX Version > Supported NIC
Scope: auxiliary
Manual version: 3.6u1
Source: _w_m_x_d_o_c__s_u_p_p_o_r_t__s_p_e_c__r_t_x__n_i_c.html

## Supported NIC

Part: 1/4

When using WMX3, we recommend using the Intel i210 NIC.

Untested NICs have not been verified by us, but should theoretically work based on the specification of the chipset.

The following tables contain a list of supported NICs, sorted by each kind of driver.

The list includes three support status:

Notation | Condition
〇 | Supported in theory and Tested.
△ | Supported in theory and Untested.
× | Not Supported in theory.

Remark:If a NIC is not listed on this page, it will typically be considered 'Not Supported (×)' with few exceptions.

RtIGC_SSS.rtdll

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x8086 | 0x15F2 | Intel I225-LM Ethernet Controller | × | 〇
0x8086 | 0x15F3 | Intel I225-V Ethernet Controller | × | 〇 | PreferMsi=1 is recommended
0x8086 | 0x3100 | Intel I225-K Ethernet Controller | × | △
0x8086 | 0x15F8 | Intel I225-I Ethernet Controller | × | △
0x8086 | 0x15F7 | Intel I220-V Ethernet Controller | × | △
0x8086 | 0x3101 | Intel I225-K2 Ethernet Controller | × | △
0x8086 | 0x5502 | Intel I225-LMvP Ethernet Controller | × | △
0x8086 | 0x5504 | Intel I226-K Ethernet Controller | × | △
0x8086 | 0x0D9F | Intel I225-IT Ethernet Controller | × | △
0x8086 | 0x125B | Intel I226-LM Ethernet Controller | × | △
0x8086 | 0x125C | Intel I226-V Ethernet Controller | × | △
0x8086 | 0x125D | Intel I226-IT Ethernet Controller | × | △
0x8086 | 0x125E | Intel I221-V Ethernet Controller | × | △
0x8086 | 0x125F | Intel I226(blankNVM) Ethernet Controller | × | △
0x8086 | 0x15FD | Intel I225(blankNVM) Ethernet Controller | × | △

RtIGB_SSS.rtdll

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x8086 | 0x1533 | Intel I210 T1 Copper-only Ethernet Controller | 〇 | 〇
0x8086 | 0x1521 | Intel I350 Quad/Dual PCIe Copper Ethernet Controller | 〇 | 〇 | No MSI-X
0x8086 | 0x1539 | Intel I211-AT Ethernet Controller | 〇 | 〇
0x8086 | 0x157B | Intel I210 Flash-less Copper-only Ethernet Controller | △ | △
0x8086 | 0x1523 | Intel I350 Quad/Dual PCIe 1000BASE-KX/BX Ethernet Controller | △ | △ | No MSI-X
0x8086 | 0x1520 | Intel I350 Ethernet Controller Virtual Function | × | × | No MSI-X
0x8086 | 0x1522 | Intel I350 Gigabit Fiber Network Connection | × | × | No MSI-X
0x8086 | 0x1524 | Intel I350 Gigabit Connection | × | × | No MSI-X
0x8086 | 0x152F | Intel I350 Virtual Function | × | × | No MSI-X
0x8086 | 0x1531 | Intel I210 Gigabit Unprogrammed | × | ×
0x8086 | 0x1536 | Intel I210 Fiber Network Connection | × | ×
0x8086 | 0x1537 | Intel I210 Gigabit Backplane Connection | × | ×
0x8086 | 0x1538 | Intel I210 Gigabit Network Connection | × | ×
0x8086 | 0x157C | Intel I210 Gigabit Backplane Connection | × | ×
0x8086 | 0x15F6 | Intel I210 Gigabit Ethernet Connection | × | ×
0x8086 | 0x157B | Intel I210 Flash-less Copper-only Ethernet Controller | × | ×

RtIPCH_SSS.rtdll

## Supported NIC

Part: 2/4

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x8086 | 0x153A | Intel I217LM PHY 1000BASE with C220 Ethernet Controller | 〇 | 〇
0x8086 | 0x153B | Intel I217V PHY 1000BASE with C220 Ethernet Controller | 〇 | 〇
0x8086 | 0x15A1 | Intel I218V PHY 1000BASE with Ethernet Controller | 〇 | 〇
0x8086 | 0x1526 | Intel 82576 Gigabit ET2 Quad Port Server Adapter | 〇 | 〇
0x8086 | 0x10C9 | Intel 82576 Gigabit ET/ET2/EF Server Adapter | 〇 | 〇
0x8086 | 0x15B8 | Intel PCH SPT I219 V2 Ethernet Controller | 〇 | 〇
0x8086 | 0x1502 | Intel 82579 Ethernet Controller Integrated with the Intel C202 PCH, C216 PCH, or C220 PCH | 〇 | 〇 | Not C200
0x8086 | 0x10A7 | Intel 82575EB Gigabit Ethernet Controller | 〇 | 〇
0x8086 | 0x155A | Intel I218LM PHY 1000BASE with Ethernet Controller | 〇 | 〇 | Not recommended: Packet loss is observed.
0x8086 | 0x1559 | Intel I218V PHY 1000BASE with Ethernet Controller | △ | △
0x8086 | 0x15A3 | Intel I218V PHY 1000BASE with Ethernet Controller | △ | △
0x8086 | 0x15A2 | Intel I218LM PHY 1000BASE with Ethernet Controller | △ | △
0x8086 | 0x15A0 | Intel I218LM PHY 1000BASE with Ethernet Controller | △ | △
0x8086 | 0x10E6 | Intel 82576 Gigabit ET/ET2/EF Server Adapter | △ | △
0x8086 | 0x10E7 | Intel 82576 Gigabit ET/ET2/EF Server Adapter | △ | △
0x8086 | 0x10BA | Intel 80003ES2 Ethernet Controller Copper SPT | △ | △
0x8086 | 0x10BB | Intel 80003ES2 Ethernet Controller Serdes SPT | △ | △
0x8086 | 0x1096 | Intel 80003ES2 Ethernet Controller Copper DPT | △ | △
0x8086 | 0x1098 | Intel 80003ES2 Ethernet Controller Serdes DPT | △ | △
0x8086 | 0x1049 | Intel ICH8 IGP M AMT Ethernet Controller | △ | △
0x8086 | 0x104A | Intel ICH8 IGP AMT Ethernet Controller | △ | △
0x8086 | 0x104C | Intel ICH8 IFE Ethernet Controller | △ | △
0x8086 | 0x10C4 | Intel ICH8 IFE GT Ethernet Controller | △ | △
0x8086 | 0x10C5 | Intel ICH8 IFE G Ethernet Controller | △ | △
0x8086 | 0x104D | Intel ICH8 IGP M Ethernet Controller | △ | △
0x8086 | 0x1501 | Intel ICH8 82567 V3 Ethernet Controller | △ | △
0x8086 | 0x10F5 | Intel ICH9 IGP M AMT Ethernet Controller | △ | △
0x8086 | 0x10BD | Intel ICH9 IGP AMT Ethernet Controller | △ | △
0x8086 | 0x294C | Intel ICH9 IGP C Ethernet Controller | △ | △
0x8086 | 0x10BF | Intel ICH9 IGP M Ethernet Controller | △ | △
0x8086 | 0x10CB | Intel ICH9 IGP M V Ethernet Controller | △ | △
0x8086 | 0x10C0 | Intel ICH9 IFE Ethernet Controller | △ | △
0x8086 | 0x10C3 | Intel ICH9 IFE GT Ethernet Controller | △ | △
0x8086 | 0x10C2 | Intel ICH9 IFE G Ethernet Controller | △ | △
0x8086 | 0x10E5 | Intel ICH9 BM Ethernet Controller | △ | △
0x8086 | 0x10F6 | Intel 82574LA Ethernet Controller | △ | △
0x8086 | 0x10CC | Intel ICH10 R BM LM Ethernet Controller | △ | △
0x8086 | 0x10CD | Intel ICH10 R BM LF Ethernet Controller | △ | △
0x8086 | 0x10CE | Intel ICH10 R BM V Ethernet Controller | △ | △
0x8086 | 0x10DE | Intel ICH10 D BM LM Ethernet Controller | △ | △
0x8086 | 0x10DF | Intel ICH10 D BM LF Ethernet Controller | △ | △
0x8086 | 0x1525 | Intel ICH10 D BM V Ethernet Controller | △ | △
0x8086 | 0x10EA | Intel PCH M HV LM Ethernet Controller | △ | △
0x8086 | 0x10EB | Intel PCH M HV LC Ethernet Controller | △ | △
0x8086 | 0x10EF | Intel PCH D HV DM Ethernet Controller | △ | △
0x8086 | 0x10F0 | Intel PCH D HV DC Ethernet Controller | △ | △
0x8086 | 0x156F | Intel PCH SPT I219 LM Ethernet Controller | △ | △
0x8086 | 0x1570 | Intel PCH SPT I219 V Ethernet Controller | △ | △
0x8086 | 0x15B7 | Intel PCH SPT I219 LM2 Ethernet Controller | △ | △
0x8086 | 0x15B9 | Intel PCH SPT I219 LM3 Ethernet Controller | △ | △
0x8086 | 0x10D9 | Intel 82571EB Ethernet Controller Serdes Dual | △ | △
0x8086 | 0x10DA | Intel 82571EB Ethernet Controller Serdes Quad | △ | △
0x8086 | 0x10BC | Intel 82571EB Ethernet Controller Copper Quad LP | △ | △
0x8086 | 0x10A5 | Intel 82571EB Ethernet Controller Fiber Quad | △ | △
0x8086 | 0x10D5 | Intel 82571PT Ethernet Controller Copper Quad | △ | △
0x8086 | 0x1503 | Intel 82579V Gigabit Network Adapter | △ | △
0x8086 | 0x15D7 | Intel I219 LM4 | △ | △
0x8086 | 0x15D8 | Intel I219 V4 | △ | △
0x8086 | 0x15E3 | Intel I219 LM5 | △ | △
0x8086 | 0x15D6 | Intel I219 V5 | △ | △
0x8086 | 0x15BD | Intel I219 LM6 | △ | △
0x8086 | 0x15BE | Intel I219 V6 | △ | △
0x8086 | 0x15BB | Intel I219 LM7 | △ | △
0x8086 | 0x15BC | Intel I219 V7 | △ | △
0x8086 | 0x15DF | Intel I219 LM8 | △ | △
0x8086 | 0x15E0 | Intel I219 V8 | △ | △
0x8086 | 0x15E1 | Intel I219 LM9 | △ | △
0x8086 | 0x15E2 | Intel I219 V9 | △ | △
0x8086 | 0x0D4E | Intel I219 LM10 | △ | △
0x8086 | 0x0D4F | Intel I219 V10 | △ | △
0x8086 | 0x0D4C | Intel I219 LM11 | △ | △
0x8086 | 0x0D4D | Intel I219 V11 | △ | △
0x8086 | 0x0D53 | Intel I219 LM12 | △ | △
0x8086 | 0x0D55 | Intel I219 V12 | △ | △
0x8086 | 0x15FB | Intel I219 LM13 | 〇 | 〇
0x8086 | 0x15FC | Intel I219 V13 | 〇 | 〇
0x8086 | 0x15F9 | Intel I219 LM14 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x15FA | Intel I219 V14 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x15F4 | Intel I219 LM15 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x15F5 | Intel I219 V15 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x1A1E | Intel I219 LM16 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x1A1F | Intel I219 V16 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x1A1C | Intel I219 LM17 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x1A1D | Intel I219 V17 | × | × | Possible to release on a trial basis. Please contact us.

## Supported NIC

Part: 3/4

0x8086 | 0x550A | Intel I219 LM18 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x550B | Intel I219 V18 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x550C | Intel I219 LM19 | × | × | Possible to release on a trial basis. Please contact us.
0x8086 | 0x550D | Intel I219 V19 | × | × | Possible to release on a trial basis. Please contact us.

RtE1000_SSS.rtdll

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x8086 | 0x100E | Intel 82540EM Pro 1000 MT Desktop | 〇 | 〇 | Only line-based
0x8086 | 0x107C | Intel 82541GI/82541PI LF Pro 1000 GT Desktop | 〇 | 〇 | Only line-based
0x8086 | 0x107D | Intel 82572 PT Gigabit Ethernet Controller | 〇 | 〇
0x8086 | 0x109A | Intel PRO/1000 PL Network Adapter | 〇 | 〇
0x8086 | 0x104B | Intel 82566 DC Gigabit Ethernet Controller | 〇 | 〇
0x8086 | 0x10D3 | Intel 82574L Gigabit Ethernet Controller | 〇 | 〇
0x8086 | 0x1010 | Intel PRO/1000 MT Dual Port Gigabit Ethernet Adapter | △ | △ | Only line-based
0x8086 | 0x1000 | Intel 82542 Gigabit Ethernet Controller | △ | △
0x8086 | 0x1004 | Intel 82543GC Gigabit Ethernet Controller Copper | △ | △
0x8086 | 0x1003 | Intel 82543PC Ethernet Controller Copper | △ | △
0x8086 | 0x100D | Intel 82544GC LOM Gigabit Ethernet Controller | △ | △
0x8086 | 0x1015 | Intel 82540EM LOM Gigabit Ethernet Controller PRO/1000 MT Mobile Connection | △ | △
0x8086 | 0x1016 | Intel 82540EP LOM Gigabit Ethernet Controller | △ | △
0x8086 | 0x1017 | Intel 82540EP Gigabit Ethernet Controller LOM | △ | △
0x8086 | 0x101E | Intel 82540EP LP Gigabit Ethernet Controller Mobile | △ | △
0x8086 | 0x100F | Intel 82545EM Copper Gigabit Ethernet Controller PRO/1000 MT Gigabit Ethernet | △ | △
0x8086 | 0x1077 | Intel 82541GI/82541EI Mobile Gigabit Ethernet Controller | △ | △
0x8086 | 0x1051 | Intel PRO/100 VE Network Connection | △ | △
0x8086 | 0x108B | Intel PRO/1000 PM Network Connection | △ | △
0x8086 | 0x108C | Intel PRO/1000 PM Network Connection | △ | △
0x8086 | 0x105E | Intel PRO/1000 PT Dual Port Ethernet Controller | △ | △
0x8086 | 0x1060 | Intel PRO/1000 PB Dual Port Server Connection | △ | △
0x8086 | 0x107E | Intel PRO/1000 PF Network Connection | △ | △
0x8086 | 0x107F | Intel PRO/1000 PB Server Connection | △ | △
0x8086 | 0x10B9 | Intel PRO/1000 PT Desktop Adapter | △ | △
0x8086 | 0x10A4 | Intel PRO/1000 PT Quad Port Server Adapter | △ | △
0x8086 | 0x150C | Intel 82583 Gigabit Ethernet Controller | △ | △
0x8086 | 0x105F | Intel PRO/1000 PF Dual Port Server Adapter | △ | △

RtRtl8168_SSS.rtdll

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x10EC | 0x8168 | Realtek 8168/8111 B/C/CP/D/DP/E/F/G PCIe Gigabit Ethernet* | 〇 | 〇
0x10EC | 0x4300 | D-Link DGE-528(T) Gigabit Ethernet Adapter | △ | △
0x10EC | 0x4302 | D-Link DGE-530(T) Gigabit Ethernet Adapter | △ | △
0x10EC | 0x8139 | Realtek 8139C+ 10/100BaseTX | △ | △
0x10EC | 0x8136 | Realtek 810xE PCIe 10/100baseTX | △ | △
0x10EC | 0x8169 | Realtek 8169/8169S/8169SB(L)/8110S/8110SB(L) Gigabit Ethernet | △ | △
0x10EC | 0x8167 | Realtek 8169SC/8110SC Single-chip Gigabit Ethernet | △ | △
0x1259 | 0xC107 | Corega CG-LAPCIGT (RTL8169S) Gigabit Ethernet | △ | △
0x1737 | 0x1032 | Linksys EG1032 (RTL8169S) Gigabit Ethernet | △ | △
0x16EC | 0x0116 | US Robotics 997902 (RTL8169S) Gigabit Ethernet | △ | △

*The products that have been tested are only the following hardware IDs and chipsets.

PCI\VEN_10EC&DEV_8168&SUBSYS_83A31043&REV_03 PCI\VEN_10EC&DEV_8168&SUBSYS_816810EC&REV_03 PCI\VEN_10EC&DEV_8168&SUBSYS_816810EC&REV_02 PCI\VEN_10EC&DEV_8168&SUBSYS_2A90103C&REV_03 PCI\VEN_10EC&DEV_8168&SUBSYS_012310EC&REV_02 Realtek 8168C
Spin 2 Realtek 8168C Realtek 8168CP Realtek 8168D

Rt8257x_SSS.rtdll

## Supported NIC

Part: 4/4

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x8086 | 0x10c9 | Intel 82576 Gigabit ET/ET2/EF Server Adapter | 〇 | 〇
0x8086 | 0x1526 | Intel Gigabit ET2 Quad Port Server Adapter | △ | △
0x8086 | 0x10A7 | Intel 82575EB Gigabit Ethernet Controller | △ | △
0x8086 | 0x10e6 | Intel 82576 Gigabit ET/ET2/EF Server Adapter | △ | △
0x8086 | 0x10e7 | Intel 82576 Gigabit ET/ET2/EF Server Adapter | △ | △

Rt82580_SSS.rtdll

Vendor ID | Device ID | Device Name | RTX 3.x | RTX 4.x | Remarks
0x8086 | 0x150E | Intel 82580 Quad Port 10/100/1000 Mb/s Ethernet Controller | 〇 | 〇
0x8086 | 0x150F | Intel 82580 Quad port 10/100/1000 Mb/s Ethernet Controller - Fiber | △ | △
0x8086 | 0x1510 | Intel 82580 Quad port 10/100/1000 Mb/s Ethernet controller - 1000BASEKX/1000BASEBX Backplane | △ | △
0x8086 | 0x1511 | Intel 82580 Quad Port 10/100/1000 Mb/s Ethernet Controller - External SGMII PHY | △ | △
0x8086 | 0x1516 | Intel 82580 Dual port 10/100/1000 Mb/s Ethernet Controller - Copper | △ | △
