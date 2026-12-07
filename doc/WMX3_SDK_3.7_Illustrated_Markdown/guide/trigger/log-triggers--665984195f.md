# Log Triggers

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Data Log > Log Triggers
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__l_o_g__t_r_i_g_g_e_r.html

## Log Triggers

Instead of immediately starting to log data when the StartLog function is called, a trigger can be specified. If a trigger is specified, the log data will start to be collected when the trigger is satisfied.

Triggers are specified using the LogChannelOptions class that is passed using the SetLogOption function.

## Condition Trigger

To set a condition trigger, set triggerOnCondition to 1.

For each module that can collect log data, a different condition is checked. The conditions are listed in the following table.

Module | Description
CoreMotion | If at least one data from the CoreMotionLogInput class is logged, then the trigger is satisfied when any of the following occurs. The position command changes for one of the Position mode axes that are logged. The velocity
command changes for one of the Velocity mode axes that are logged. The torque command changes for one of the Torque mode axes that are logged.
Log | No trigger condition is associated with this module.
IO | No trigger condition is associated with this module.
UserMemory | No trigger condition is associated with this module.
Platform | For additional information, see each Platform page.

## Condition Trigger > Event Trigger

To set an event trigger, set triggerOnEvent to 1 and triggerEventID to the event ID of the event that will trigger logging.

The SetEvent function is used to set an event and retrieve its event ID.

If both a condition trigger and an event trigger are specified, the log data will start to be collected when either trigger is satisfied.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
