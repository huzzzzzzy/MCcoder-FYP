# Output Bitmask Functions

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > I/O > Output Bitmask Functions
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__i_o__b_i_t_m_a_s_k.html

## Output Bitmask Functions

Output functions containing "BitMask" are Output bitmask functions, which enable or disable operation on specific output bits.

The following figure shows the result(Result) of bit mask setting(BitMask) and IOApi operation(SetOutBit) for a specific output address value(Original).

The following functions are used to enable or disable the output bitmask function.

SetOutBitMaskBitMode GetOutBitMaskBitMode

The following functions are used to set value of output bitmask.

SetOutBitMaskBit SetOutBitMaskByte SetOutBitMaskBytes SetOutBitMaskBits

The following functions are used to get the current value of output bitmask.

GetOutBitMaskBit GetOutBitMaskByte GetOutBitMaskBytes

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_IO\_BITMASK\_image0.png](../../illustrations/WMXDOC_FUNC_IO_BITMASK_image0.png)](../../illustrations/WMXDOC_FUNC_IO_BITMASK_image0.png)

WMXDOC\_FUNC\_IO\_BITMASK\_image0.png
