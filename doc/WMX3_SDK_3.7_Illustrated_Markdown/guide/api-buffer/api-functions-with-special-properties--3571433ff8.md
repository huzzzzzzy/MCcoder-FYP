# API Functions with Special Properties

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > API Functions with Special Properties
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__s_p_e_c_i_a_l.html

## API Functions with Special Properties

This page summarizes the API functions that have special properties when used with the API buffer.

## API Buffer Control Functions

Some API functions related to API buffer control cannot be stored in the API buffer and are executed immediately, even after calling StartRecordBufferChannel . This includes the following functions:

CreateApiBuffer FreeApiBuffer StartRecordBufferChannel EndRecordBufferChannel GetRecordingBufferChannel ApiBuffer::GetStatus

## API Buffer Control Functions > Functions That Cannot Be Executed from the API Buffer

Some API functions related to engine control or that otherwise use a different data flow channel cannot be stored in the API buffer and are executed immediately, even after calling StartRecordBufferChannel . See Function Calls for Special
Processing for a list of these functions.

## API Buffer Control Functions > Functions That Can Only Be Executed From the API Buffer

Some API functions in the ApiBuffer class cannot be executed directly, and can only be executed by first placing them in the API buffer. The following functions will return an error if they are called before calling StartRecordBufferChannel
.

ApiBuffer::Sleep ApiBuffer::Wait ApiBuffer::FlowIf ApiBuffer::FlowElseIf ApiBuffer::FlowElse ApiBuffer::FlowEndIf

## API Buffer Control Functions > Functions That Behave Differently When Executed From the API Buffer

The following functions automatically generate a default size PVT buffer when called for an axis for the first time after starting the WMX3 Engine. However, when these functions are called from the API buffer, a PVT buffer will not be
automatically generated. The CreatePVTBuffer function must be called manually before calling these functions from the API buffer.

StartPVT StartPT StartVT StartAT

The following functions automatically generate a default size path interpolation buffer when called for an axis for the first time after starting the WMX3 Engine. However, when these functions are called from the API buffer, a path
interpolation buffer will not be automatically generated. The CreatePathIntplBuffer function must be called manually before calling these functions from the API buffer.

StartPathIntplPos StartPathIntplMov StartPathIntpl3DPos StartPathIntpl3DMov

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
