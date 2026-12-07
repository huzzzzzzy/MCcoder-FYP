# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: Motion Programming Guideline > Other Functions > Events > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__b_a_s_i_c.html

## Overview

Events allow a specific action to automatically execute when a condition is satisfied.

Up to maxEvents events may be defined at any time.

The following figure shows the parts that comprise an event.

## Event ID

The Event ID is an identification number that uniquely identifies an event.

For detailed specifications, see ID Numbers .

## Event ID > Event Input

The event input is represented by the EventInput class.

This defines the condition that will trigger the event. One of several classes that inherit EventInput is used (the EventInput class cannot be directly instantiated). Each class is defined in a separate module, and contains several types of
conditions.

These classes are shown in the following figure.

A description of each class and the input types defined in that class are listed below.

Core Motion Inputs - Defines event conditions that trigger the event based on the axis motion. Parameters are specified with the CoreMotionEventInput class. Event Inputs - Defines event conditions that trigger the event based on other
events. Parameters are specified with the EventApiEventInput class. I/O Inputs - Defines event conditions that trigger the event based on I/O states. Parameters are specified with the IOEventInput class. User Memory Inputs - Defines event
conditions that trigger the event based on user memory states. Parameters are specified with the UserMemoryEventInput class.

## Event ID > Event Output

The event output is represented by the EventOutput class.

This defines the action to execute when the event triggers. One of several classes that inherit EventOutput is used (the EventOutput class cannot directly be instantiated). Each class is defined in a separate module, and contains several
types of actions.

These classes are shown in the following figure.

A description of each class and the output types defined in that class are listed below.

Core Motion Outputs - Defines event actions that execute axis motion or trigger the flight recorder. Parameters are specified with the CoreMotionEventOutput class. Event Outputs - Defines event actions that enables other events. Parameters
are specified with the EventApiEventOutput class. API Buffer Outputs - Defines event actions that execute the API buffer. Parameters are specified with the ApiBufferEventOutput class. I/O Outputs - Defines event actions that set the I/O
outputs. Parameters are specified with the IOEventOutput class. User Memory Outputs - Defines event actions that set the user memory. Parameters are specified with the UserMemoryEventOutput class.

## Event ID > Event Option

Event options are specified using the EventOption class.

This class is optional and may be omitted when defining the event, in which case the event will be defined with all options disabled.

Note that if the event is defined without setting the enable option, the event will not trigger until it is enabled with the EnableEvent function.

After defining the above values, the event can be registered with the SetEvent function.

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_EVT\_image0.png](../../illustrations/WMXDOC_FUNC_EVT_image0.png)](../../illustrations/WMXDOC_FUNC_EVT_image0.png)

WMXDOC\_FUNC\_EVT\_image0.png

[![WMXDOC\_FUNC\_EVT\_image1.png](../../illustrations/WMXDOC_FUNC_EVT_image1.png)](../../illustrations/WMXDOC_FUNC_EVT_image1.png)

WMXDOC\_FUNC\_EVT\_image1.png

[![WMXDOC\_FUNC\_EVT\_image2.png](../../illustrations/WMXDOC_FUNC_EVT_image2.png)](../../illustrations/WMXDOC_FUNC_EVT_image2.png)

WMXDOC\_FUNC\_EVT\_image2.png
