# Memory Log Statuses

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Memory Log > Memory Log Statuses
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_e_m_o_r_y__l_o_g__s_t_a_t_u_s.html

## Memory Log Statuses

The current status of a log channel can be obtained with the GetMemoryLogStatus function.

The GetMemoryLogStatus function returns statuses in the MemoryLogStatus struct.

The following table lists the statuses in the MemoryLogStatus struct.

Status | Description
bufferOpened | Whether the memory log channel has opened buffer memory for use in memory log control. This status will be TRUE if buffer memory has been opened and FALSE otherwise. Buffer memory is opened when the OpenMemoryLogBuffer
function is called. The buffer memory is closed (and this status will become FALSE) when the CloseMemoryLogBuffer function is called.
logState | The state of the log channel. The state is represented by the LogState enumerator.
samplesToCollect | The total number of samples to be collected during the logging operation.
samplesCollected | The number of samples that have been collected in the logging operation.
usageRate | The ratio of the amount of memory log buffer space occupied to the total amount of memory log buffer space. This value is between 0 and 1.
overflowFlag | If this value is 1, overflow has occurred
interruptPeriod | The period of the interrupt (cyclic handler) that processes this memory log channel. [ms].

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
