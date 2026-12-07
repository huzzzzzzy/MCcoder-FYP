# I/O Constants

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Constants > I/O Constants
Scope: programming
Source: _w_m_x_d_o_c__c_o_n_s_t_a_n_t_s__i_o.html

## I/O Constants

I/O constants are referenced inside the I/O module.

For the .NET library, these constants are defined in the IOConstants class.

Constant | Type | Value | Description
maxIoLogAddressSize | int | 256 | The maximum number of contiguous segments of the I/O space for which log data can be collected at one time.
maxIoLogFormatSize | int | 100 | The maximum number of contiguous segments of the I/O space for which formatted log data can be collected at one time.
maxLogOutputIoInputByteSize | int | 128 | The maximum number of I/O input bytes that can be retrieved at one time using a derived class of LogOutput class. A byte is fully counted toward this limit even if only one bit of the byte is
logged.
maxLogOutputIoOutputByteSize | int | 128 | The maximum number of I/O output bytes that can be retrieved at one time using a derived class of LogOutput class. A byte is fully counted toward this limit even if only one bit of the byte is
logged.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
