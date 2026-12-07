# Loggable Data

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: Motion Programming Guideline > Other Functions > Memory Log > Loggable Data
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_e_m_o_r_y__l_o_g__d_a_t_a.html

## Loggable Data

The following tables show the data that can be logged by each module. To specify the data to be logged by a module, call the SetMemoryLog function passing in an object of a class that inherits LogInput defined in that module.

To retrieve the data logged by a module, call GetMemoryLogData by passing an object of the class that inherits from LogOutput defined in the module.

Log Module
Log Data Specification Class: | LogApiLogInput
Log Data Retrieving Class: | LogApiLogOutput
Required Buffer Memory Size: | 8 * ( maxLogBufferSampleSize + maxMemLogBufferSize )
Loggable Data: | CycleCounter

The data that can be logged using just the Log module are CycleCounter . CycleCounter is equal to the cycleCounter member of CoreMotionStatus .

If SetMemoryLog is never called passing in a LogApiLogInput object, just call OpenMemoryLogBuffer and the CycleCounter will be automatically logged.

Unlike the data log function, it is not possible to specify the Time as the value of the type member of the LogApiLogInput class.

The required buffer memory size is 8832 bytes, assuming maxLogBufferSampleSize is 80 and maxMemLogBufferSize is 1024.

CoreMotion Module
Log Data Specification Class: | CoreMotionLogInput
Log Data Retrieving Class: | CoreMotionLogOutput
Required Buffer Memory Size: | 152 * Number of Axes Logging Data * ( maxLogBufferSampleSize + maxMemLogBufferSize )
Loggable Data: | All the data listed in CoreMotionAxisLogInput

The data that can be logged using the CoreMotion module are same as the data log function. Also see Loggable Data .

The required buffer memory size for one axis is 167808 bytes, assuming maxLogBufferSampleSize is 80 and maxMemLogBufferSize is 1024. The required buffer memory size for 128 axes is 21479424 bytes. The required buffer memory size is not
affected by the number of different data to log for each axis.

IO Module
Log Data Specification Class: | IOLogInput
Log Data Retrieving Class: | IoLogOutput
Required Buffer Memory Size: | ( maxIoInSize + maxIoOutSize ) * ( maxLogBufferSampleSize + maxMemLogBufferSize )
Loggable Data: | I/O bits

I/O data can be logged bit by bit using the IO module.

As with the data log function, the inputIOAddress array, inputSize member, outputIOAddress array, and outputSize member in the IOLogInput class is used to log input and output bit signals. Also see Loggable Data .

However, the inputIOLogFormat array, inputIOFormatCount member, outputIOLogFormat array, and outputIOFormatCount member of the IOLogInput class cannot be used.

The required buffer memory size is 17664000 bytes, assuming maxIoInSize is 8000, maxIoOutSize is 8000, maxLogBufferSampleSize is 80, and maxMemLogBufferSize is 1024. The required buffer memory size is not affected by the amount of I/O data
to log.

UserMemory Module
Log Data Specification Class: | UserMemoryLogInput
Log Data Retrieving Class: | UserMemoryLogOutput
Required Buffer Memory Size: | ( maxUserMemoryLogAddressSize + maxUserMemoryLogFormatSize * 9) * ( maxLogBufferSampleSize + maxMemLogBufferSize )
Loggable Data: | User Memory bits

User memory data can be logged bit by bit using the UserMemory module.

As with the data log function, the mAddress array and mAddressSize member in the UserMemoryLogInput class is used to log user memory bit signals. Also see Loggable Data .

However, the mLogFormat array and mFormatCount member of the UserMemoryLogInput class cannot be used.

The required buffer memory size is 2649600 bytes, assuming maxUserMemoryLogAddressSize is 1500, maxUserMemoryLogFormatSize is 100, maxLogBufferSampleSize is 80, and maxMemLogBufferSize is 1024. The required buffer memory size is not
affected by the amount of user memory data to log.

Platform Module

Data specific to each platform can be logged using the Platform module.

For additional information, see each Platform page.

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
