# Output

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Position Synchronous Output (PSO) > Output
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_s_o__o_u_t_p_u_t.html

## Output

The output of the PSO is specified using the PSOOutput class. The following values are specified.

Parameter | Description
outputType | If set to IOOutput , the output is set to an I/O output bit. If set to UserMemory , the output is set to a user memory bit.
byteAddress | The byte address of the I/O output bit or user memory bit.
bitAddress | The bit address of the I/O output bit or user memory bit.
invert | If set to 0, the output is set to 1 when the PSO comparison yields true and 0 otherwise. If set to 1, the output is set to 0 when the PSO comparison yields true and 0 otherwise.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
