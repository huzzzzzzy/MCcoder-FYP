# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Log > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_i__l_o_g__b_a_s_i_c.html

## Overview

The API log records which API functions have been called by the user. The sequence of API function calls and associated information such as the function arguments, return value, and the device ID of the device that called the API function
are saved to the API log file.

The API log data is first stored in buffer memory and then saved to file in binary format. Information can be extracted from the API log file using the provided API functions.

Data of most API function calls are saved to the API log file. However, API function calls that are not processed by the API process threads are not saved. See Function Calls for Special Processing for a list of these functions.

API function calls from all devices are saved to the same API log. Parameters can be set to only record API function calls from specific devices. See Devices for more information regarding devices.

While copying the data of an API function call to the buffer memory, the execution of new API function calls are delayed. This introduces a bottleneck that may affect the order and speed at which API function calls are processed.

When using the API buffer (see API Buffer ), the data of an API function call is saved to the API log file when it is recorded to the API buffer, but not when it is executed from the API buffer.

To use the API log, the following functions must be called.

SetApiLog This function sets the parameters for the API log. The file path to save the API log file to is specified with this function. Additional API log options and buffer memory size may optionally be specified. StartApiLog This function
starts collecting and saving data to the API log file. StopApiLog This function stops collecting and saving data to the API log file. This function must be called before information can be extracted from the API log file. OpenApiLogFile
This function opens the API log file so that information can be extracted from it. GetApiLogData This function extracts the information of one API function call from the API log file. A string representation of the API function call can be
obtained by calling the ApiLogToString function of the module that defines the API function that was called . The module ID of the module that defines the API function can be found in the ApiLogInfo.moduleId value returned by GetApiLogData
. CloseApiLogFile This function closes the API log file.

## Saving Data to the API Log File

The following figure illustrates the process of saving data to the API log file.

## Saving Data to the API Log File > Extracting Data From the API Log File

The following figure illustrates the process to extracting data from the API log file.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_API\_LOG\_image0.png](../../illustrations/WMXDOC_FUNC_API_LOG_image0.png)](../../illustrations/WMXDOC_FUNC_API_LOG_image0.png)

WMXDOC\_FUNC\_API\_LOG\_image0.png

[![WMXDOC\_FUNC\_API\_LOG\_image1.png](../../illustrations/WMXDOC_FUNC_API_LOG_image1.png)](../../illustrations/WMXDOC_FUNC_API_LOG_image1.png)

WMXDOC\_FUNC\_API\_LOG\_image1.png
