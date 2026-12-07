# Event Inputs

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Other Functions > Events > Inputs > Event Inputs
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__i_n_p_u_t__e_v_e_n_t.html

## Event Inputs

Event type inputs are defined using the EventApiEventInput class.

Input | Description
None | The condition always evaluates to FALSE.
AnotherEvent | Evaluates to TRUE when the input function of another specified event evaluates to TRUE.
DelayAnotherEvent | Evaluates to TRUE when the input function of another specified event has continuously evaluated to TRUE for at least the specified amount of time.
OrEvent | Evaluates to TRUE when the input function of either of two other specified events evaluates to TRUE.
AndEvent | Evaluates to TRUE when the input function of both of two other specified events evaluate to TRUE.
XorEvent | Evaluates to TRUE when the input function of only one of the two other specified events evaluates to TRUE.
DeviceCloseEvent | Evaluates to TRUE when the specified device is closed. This condition does not evaluate to TRUE when the specified device has timed out due to the watchdog time out period elapsing. See Devices for additional information
on devices.
DeviceTimeoutEvent | Evaluates to TRUE when the specified device has timed out due to the watchdog time out period elaspsing. See Watchdog for additional information on the watchdog function.
