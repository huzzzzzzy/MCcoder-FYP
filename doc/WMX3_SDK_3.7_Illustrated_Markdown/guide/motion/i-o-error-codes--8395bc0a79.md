# I/O Error Codes

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: Motion Programming Guideline > Error Codes > I/O Error Codes
Scope: programming
Source: _w_m_x_d_o_c__e_r_r_c_o_d_e__i_o.html

## I/O Error Codes

I/O error codes are defined in the IOErrorCode class. Functions in the IO class may return these errors.

Error | Code (Decimal) | Code (Hex) | Description | Resolution
SharedMemoryNull | 81920 | 0x14000 | Shared memory is null. | Create a new IO class to call the function from. Otherwise, restart the engine, or restart the PC.
IOCountOutOfRange | 81921 | 0x14001 | IO count is out of range. | Verify that the specified IO count is within range.

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
