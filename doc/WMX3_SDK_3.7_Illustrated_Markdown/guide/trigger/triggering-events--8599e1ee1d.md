# Triggering Events

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Events > Triggering Events
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__t_r_g.html

## Triggering Events

Events will trigger when one of the following occurs while the event is enabled.

The event condition (as defined by the EventInput ) changes from FALSE to TRUE (a rising edge was detected in the input condition). The enable state of the event is set to TRUE using the EnableEvent function, and the event condition is TRUE
when this occurs. The event is defined with the SetEvent , the initial enable state of the event is set to TRUE, and the event condition is TRUE when this occurs. The event condition is TRUE, and was TRUE the last time that the event
condition was evaluated, but the event output action (as defined by the EventOutput ) failed to execute because of an error.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
