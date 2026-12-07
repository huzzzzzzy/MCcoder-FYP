# Cyclic Buffer Error Codes

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Error Codes > Cyclic Buffer Error Codes
Scope: programming
Source: _w_m_x_d_o_c__e_r_r_c_o_d_e__c_y_c_l_i_c_b_u_f_f_e_r.html

## Cyclic Buffer Error Codes

Cyclic Buffer error codes are defined in the CyclicBufferErrorCode class. Functions in the CyclicBuffer class may return these errors.

Error | Code (Decimal) | Code (Hex) | Description | Resolution
CreateBufferFailed | 77824 | 0x13000 | Failed to create buffer memory. | Reduce the memory size requested for the cyclic buffer.
BufferIsNull | 77825 | 0x13001 | Buffer is null. | Create a new CyclicBuffer class to call the function from. Otherwise, restart the engine, or restart the PC.
OpenBufferError | 77826 | 0x13002 | Failed to open buffer memory. | Call the function again, restart the engine, or restart the PC.
BufferIsNotOpened | 77827 | 0x13003 | Buffer memory is not opened. | Open the buffer memory.
BufferSizeIsNotEnough | 77828 | 0x13004 | Buffer memory size is too small. | Specify a larger buffer memory size.
LockBufferFailed | 77829 | 0x13005 | Failed to obtain lock for buffer memory. | Call the function again, restart the engine, or restart the PC.
BufferAlreadyOpened | 77830 | 0x13006 | Buffer memory is already opened. | Call the function while the buffer memory is not open.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
