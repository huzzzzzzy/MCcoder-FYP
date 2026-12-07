# User Memory Inputs

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Events > Inputs > User Memory Inputs
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__i_n_p_u_t__u_s_e_r_m_e_m_o_r_y.html

## User Memory Inputs

User Memory type inputs are defined using the UserMemoryEventInput class.

Input | Description
MBit | Evaluates to TRUE when the specified user memory bit is 1 and FALSE otherwise. Parameters are specified with the MBit struct.
NotMBit | Evaluates to TRUE when the specified user memory bit is 0 and FALSE otherwise. Parameters are specified with the NotMBit struct.
OrMBit | Evaluates to TRUE when either of the two specified user memory bits is 1, and FALSE otherwise. Parameters are specified with the OrMBit struct.
AndMBit | Evaluates to TRUE when both of the two specified user memory bits are 1, and FALSE otherwise. Parameters are specified with the AndMBit struct.
XorMBit | Evaluates to TRUE when only one of the two specified user memory bits is 1, and FALSE otherwise. Parameters are specified with the XorMBit struct.
NandMBit | Evaluates to FALSE when both of the two specified user memory bits are 1, and TRUE otherwise. Parameters are specified with the NandMBit struct.
NorMBit | Evaluates to FALSE when either of the two specified user memory bits is 1, and TRUE otherwise. Parameters are specified with the NorMBit struct.
XnorMBit | Evaluates to FALSE when only one of the two specified user memory bits is 1, and TRUE otherwise. Parameters are specified with the XnorMBit struct.
DelayMBit | Evaluates to TRUE when the specified user memory bit has continuously been 1 for at least the specified amount of time, and FALSE otherwise.
EqualMBytes | Evaluates to TRUE when the specified 1-4 byte segment of the user memory is equal to the specified value, and FALSE otherwise.
GreaterMBytes | Evaluates to TRUE when the specified 1-4 byte segment of the user memory is greater than the specified value, and FALSE otherwise.
LessMBytes | Evaluates to TRUE when the specified 1-4 byte segment of the user memory is less than the specified value, and FALSE otherwise.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image0.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image0.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image0.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image0.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image1.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image1.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image1.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image1.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image17.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image17.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image17.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image17.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image2.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image2.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image2.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image2.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image3.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image3.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image3.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image3.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image4.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image4.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image4.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image4.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image5.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image5.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image5.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image5.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image6.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image6.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image6.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image6.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image7.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image7.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image7.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image7.png
