# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Memory Log > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_e_m_o_r_y__l_o_g__b_a_s_i_c.html

## Overview

The memory log function is similar to the data log function, but the log data is stored in memory instead of to a file. The log data can be read from memory using an API function. If more log data is collected than can fit in the memory
buffer, the existing log data is overwritten starting from the oldest data.

To use the memory log, the following functions must be called. The figure shows the relationship between the functions that sets the memory log function and the functions that controls it.

OpenMemoryLogBuffer This function creates a buffer for the WMX3 engine to control the memory log function. In order to use the memory log function, this function must be called first. At the same time as the buffer is created, the log data
to be retrieved by the Log module is set. Log module retrieves the log data of the cycle counter. SetMemoryLog This function specifies the data to log. Each type of data that may be logged is associated with a module. This function must be
called once for each module containing data to be logged. For example, if axis data from the CoreMotion module and I/O data from the IO module will be logged, this function must be called twice. By default, no log data will be collected
except for the Log module. SetMemoryLogOption This function specifies options for the memory log function. Using the options, the trigger event to start logging for the memory log function can be specified. StartMemoryLog This function
starts the logging of the memory log function. The logging will not stop until the StopMemoryLog is called. GetMemoryLogData This function retrieves the data collected by the memory log function logging. A single call to this function will
retrieve data for a maximum of maxLogOutputDataSize cycles. Each data to be retrieved is associated with a module, and the log data of multiple modules can be retrieved simultaneously. However, the log data of the modules that were not
retrieved will be discarded. For example, if the CoreMotion module log data is retrieved by this function while the CoreMotion and IO modules are logging, the log data collected during that time in the IO module will be discarded.
StopMemoryLog This function stops the logging of the memory log function.

## Memory Log Example Code

The following code executes a simple log operation that logs the position command data of axis 0 and retrieves log data collected.

```cpp
CoreMotionLogInput in;
MemoryLogOptions opt;
unsigned int chnl = 0;

//Set the CoreMotion module to log the position command data of axis 0
in.axisSelection.axisCount = 1;
in.axisSelection.axis[0] = 0;
in.axisOptions.commandPos = 1;
wmxlib_Log->SetMemoryLog(chnl, &in);

//Set the options
opt.triggerEventCount = 0;
wmxlib_Log->SetMemoryLogOption(chnl, &opt);

//Start log operation
wmxlib_Log->StartMemoryLog(chnl);

//Retrieve log data
CoreMotionLogOutput out;
wmxlib_Log->GetMemoryLogData(chnl, &out);
```

## Memory Log Example Code > Memory Log Channels

Memory log operations are executed in channels numbered between 0 and maxMemLogChannel - 1.

Each memory log channel holds its own memory log parameters and executes memory log operations independent of other channels.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MEMORYLOG\_image0.png](../../illustrations/WMXDOC_FUNC_MEMORYLOG_image0.png)](../../illustrations/WMXDOC_FUNC_MEMORYLOG_image0.png)

WMXDOC\_FUNC\_MEMORYLOG\_image0.png
