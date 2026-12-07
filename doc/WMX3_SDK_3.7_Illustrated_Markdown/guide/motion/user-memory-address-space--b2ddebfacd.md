# User Memory Address Space

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > User Memory > User Memory Address Space
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__u_s_e_r__m_e_m_o_r_y__u_s_e_r__m_e_m_o_r_y.html

## User Memory Address Space

The user memory address space is similar to the Output Address Space , but the data that is contained in the user memory address space is not sent to any servo or I/O module in the network.

Most functions that operate using I/O outputs (such as Events and Data Log ) can also operate by substituting the user memory for the I/O output.

The size of the user memory address space is maxUserMemoryBytes . All bytes in the user memory address space contain 0 when the WMX3 engine is started. Data in the user memory address space can be written or read using the functions in the
UserMemory class. Expedited user memory functions read or write data from the user memory address space faster, but have restrictions. See Expedited User Memory Functions for additional information. Analog user memory functions read or
write 1 to 4 bytes from the user memory address space as a signed or unsigned integer. See Analog User Memory Functions for additional information.

The following table lists the functions that write data to the user memory address space.

Function | Expedited | Analog | Remarks
SetMBit | No | No | This function writes one bit to the user memory address space.
SetMByte | This function writes one byte to the user memory address space.
SetMBytes | This function writes multiple bytes to the user memory address space.
SetMAnalogDataChar | Yes | This function writes one byte to the user memory address space as a signed integer.
SetMAnalogDataUChar | This function writes one byte to the user memory address space as an unsigned integer.
SetMAnalogDataShort | This function writes two bytes to the user memory address space as a signed integer.
SetMAnalogDataUShort | This function writes two bytes to the user memory address space as an unsigned integer.
SetMAnalogDataInt | This function writes four bytes to the user memory address space as a signed integer.
SetMAnalogDataUInt | This function writes four bytes to the user memory address space as an unsigned integer.
SetMBitEx | Yes | No | This function writes one bit to the user memory address space.
SetMByteEx | This function writes one byte to the user memory address space.
SetMBytesEx | This function writes multiple bytes to the user memory address space.
SetMAnalogDataCharEx | Yes | This function writes one byte to the user memory address space as a signed integer.
SetMAnalogDataUCharEx | This function writes one byte to the user memory address space as an unsigned integer.
SetMAnalogDataShortEx | This function writes two bytes to the user memory address space as a signed integer.
SetMAnalogDataUShortEx | This function writes two bytes to the user memory address space as an unsigned integer.
SetMAnalogDataIntEx | This function writes four bytes to the user memory address space as a signed integer.
SetMAnalogDataUIntEx | This function writes four bytes to the user memory address space as an unsigned integer.

The following table lists the functions that read data from the user memory address space.

Function | Expedited | Analog | Remarks
GetMBit | No | No | This function reads one bit from the user memory address space.
GetMByte | This function reads one byte from the user memory address space.
GetMBytes | This function reads multiple bytes from the user memory address space.
GetMAnalogDataChar | Yes | This function reads one byte from the user memory address space as a signed integer.
GetMAnalogDataUChar | This function reads one byte from the user memory address space as an unsigned integer.
GetMAnalogDataShort | This function reads two bytes from the user memory address space as a signed integer.
GetMAnalogDataUShort | This function reads two bytes from the user memory address space as an unsigned integer.
GetMAnalogDataInt | This function reads four bytes from the user memory address space as a signed integer.
GetMAnalogDataUInt | This function reads four bytes from the user memory address space as an unsigned integer.
GetMBitEx | Yes | No | This function reads one bit from the user memory address space.
GetMByteEx | This function reads one byte from the user memory address space.
GetMBytesEx | This function reads multiple bytes from the user memory address space.
GetMAnalogDataCharEx | Yes | This function reads one byte from the user memory address space as a signed integer.
GetMAnalogDataUCharEx | This function reads one byte from the user memory address space as an unsigned integer.
GetMAnalogDataShortEx | This function reads two bytes from the user memory address space as a signed integer.
GetMAnalogDataUShortEx | This function reads two bytes from the user memory address space as an unsigned integer.
GetMAnalogDataIntEx | This function reads four bytes from the user memory address space as a signed integer.
GetMAnalogDataUIntEx | This function reads four bytes from the user memory address space as an unsigned integer.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
