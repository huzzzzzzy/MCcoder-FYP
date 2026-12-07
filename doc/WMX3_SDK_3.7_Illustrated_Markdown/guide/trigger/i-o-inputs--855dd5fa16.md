# I/O Inputs

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: Motion Programming Guideline > Other Functions > Events > Inputs > I/O Inputs
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__i_n_p_u_t__i_o.html

## I/O Inputs

I/O type inputs are defined using the IOEventInput class.

Input | Description
IOBit | Evaluates to TRUE when the specified I/O input or output bit is 1 and FALSE otherwise. Parameters are specified with the IOBit struct.
NotIOBit | Evaluates to TRUE when the specified I/O input or output bit is 0 and FALSE otherwise. Parameters are specified with the NotIOBit struct.
OrIOBit | Evaluates to TRUE when either of the two specified I/O input or output bits is 1, and FALSE otherwise. Parameters are specified with the OrIOBit struct.
AndIOBit | Evaluates to TRUE when both of the two specified I/O input or output bits are 1, and FALSE otherwise. Parameters are specified with the AndIOBit struct.
XorIOBit | Evaluates to TRUE when only one of the two specified I/O input or output bits is 1, and FALSE otherwise. Parameters are specified with the XorIOBit struct.
NandIOBit | Evaluates to FALSE when both of the two specified I/O input or output bits are 1, and TRUE otherwise. Parameters are specified with the NandIOBit struct.
NorIOBit | Evaluates to FALSE when either of the two specified I/O input or output bits is 1, and TRUE otherwise. Parameters are specified with the NorIOBit struct.
XnorIOBit | Evaluates to FALSE when only one of the two specified I/O input or output bits is 1, and TRUE otherwise. Parameters are specified with the XnorIOBit struct.
DelayIOBit | Evaluates to TRUE when the specified I/O input or output bit has continuously been 1 for at least the specified amount of time, and FALSE otherwise.
EqualIOBytes | Evaluates to TRUE when the specified 1-4 byte segment of the I/O input or output is equal to the specified value, and FALSE otherwise.
GreaterIOBytes | Evaluates to TRUE when the specified 1-4 byte segment of the I/O input or output is greater than the specified value, and FALSE otherwise.
LessIOBytes | Evaluates to TRUE when the specified 1-4 byte segment of the I/O input or output is less than the specified value, and FALSE otherwise.

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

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
