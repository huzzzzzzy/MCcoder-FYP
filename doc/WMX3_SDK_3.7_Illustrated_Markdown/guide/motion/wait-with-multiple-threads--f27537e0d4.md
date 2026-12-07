# Wait with Multiple Threads

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Wait Operation > Wait with Multiple Threads
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__w_a_i_t__m_u_l_t_i_t_h_r_e_a_d.html

## Wait with Multiple Threads

Wait functions will stop the calling thread from executing. If the user application is single-threaded, calling the Wait function will stop the GUI until the wait finishes.

To prevent this, Wait functions can be called from a separate thread with the sole purpose of executing a sequence of motion commands and Wait functions. The functions that are available for starting a new thread depend upon the language
and operating environment.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
