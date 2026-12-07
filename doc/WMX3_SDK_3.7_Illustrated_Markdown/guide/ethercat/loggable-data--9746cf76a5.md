# Loggable Data

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: EtherCAT Platform > Memory Log > Loggable Data
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_c__m_e_m_o_r_y__l_o_g__d_a_t_a.html

## Loggable Data

The following tables show the data that can be logged by the EcPlatform module. To specify the data to be logged by a module, call the SetMemoryLog function passing in an object of a class that inherits LogInput defined in that module.

To retrieve the data logged by a module, call GetMemortyLogData by passing an object of the class that inherits from LogOutput defined in the module.

EcPlatform Module
Log Data Specification Class: | EcLogInput
Log Data Retrieving Class: | EcLogOutput
Required Buffer Memory Size: | (8 * maxLogBufferSampleSize + 9 * maxMemLogBufferSize ) * Number of PDO Logging Data
Loggable Data: | PDO data

PDO data can be logged using the EcPlatform module. Pdo data can be retrieved from any master and any slave.

As with the data log function, the EcLogInput class is used to log PDO data. Also see Loggable Data .

The required buffer memory size for one PDO data is 9856 bytes, assuming maxLogBufferSampleSize is 80, and maxMemLogBufferSize is 1024. The required buffer memory size for 256 PDO datas is 2523136 bytes. The required buffer memory size is
not affected by the kind of EtherCAT object to be logged.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
