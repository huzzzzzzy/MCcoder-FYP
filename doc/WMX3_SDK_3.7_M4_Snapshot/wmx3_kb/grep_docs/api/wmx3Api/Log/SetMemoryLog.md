# wmx3Api::Log::SetMemoryLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetMemoryLog
- SetMemoryLog
- wmx3Api::Log
- Log
- WMX3APIFUNC SetMemoryLog(unsigned int channel, AxisSelection *pAxisSelection, MemoryLogOptions *pOption);

## Signatures

```cpp
WMX3APIFUNC SetMemoryLog ( unsigned int channel , LogInput * input )
```

```cpp
WMX3APIFUNC SetMemoryLog ( unsigned int channel , AxisSelection * pAxisSelection , MemoryLogOptions * pOption )
```

## Overload 1

```cpp
WMX3APIFUNC SetMemoryLog ( unsigned int channel , AxisSelection * pAxisSelection , MemoryLogOptions * pOption )
```

Source: classwmx3_api_1_1_log.html#a5dcb800e02a54efb0e93fd8cd94442a6

Set memory log settings. This function is deprecated and is replaced by the SetMemoryLog function and SetMemoryLogOption function. This function will be removed in a future version.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [in]
pAxisSelection A pointer to an AxisSelection class object that specifies the axes to collect the data of. [in] pOption A pointer to a MemoryLogOptions class object that specifies the logging options.

Remarks

The memory log function is used to collect command and feedback data at a high frequency, and instead of the logged data being saved to a text file, the logged data is recorded within memory. The logged memory is read by periodically
calling the GetMemoryLogData function.

I/O and user memory data can also be recorded by the memory log function.

After calling this function, the StartMemoryLog function can be called to start collecting memory log data. Collection of memory log data can be stopped with the StopMemoryLog function.

The GetMemoryLogData function should be called periodically to read the log data that is stored in memory. This function will check the buffer for any log data that has been stored but not yet read, and returns them. The number of cycles of
data returned can be found in the count value of the returned data. The first count indices of the logData array will contain valid log data.

The buffer for the log data can store maxMemLogBufferSize communication cycles worth of data. If data is not retrived fast enough, data will be erased from the buffer starting with the oldest data. Each call of the GetMemoryLogData function
retrives maxMemLogDataSize cycles worth of data.

## Overload 2

```cpp
WMX3APIFUNC SetMemoryLog ( unsigned int channel , LogInput * input )
```

Source: classwmx3_api_1_1_log.html#a2fed823312db67d3807977b271f84f21

Specify data to be collected by the memory log operation.

Parameters [in] channel The channel of the memory log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxMemLogChannel constant. [in] input A
pointer to an object of a class that inherits the LogInput class.

Remarks

This function specifies which data to be collected by the memory log operation.

Each module that contains data that can be logged defines a class that inherits the LogInput class. For example, the CoreMotion module defines the CoreMotionLogInput class, which can be used to collect axis data such as position commands.
The IO module defines the IOLogInput , which can be used to collect I/O data.

Data from multiple modules may be logged simultaneously. To do so, call this function multiple times, passing in a different LogInput object each time. For example, to collect the position command data of an axis and I/O data in a single
log file, call this function passing an CoreMotionLogInput object, and then call this function again passing an IOLogInput object.

If the data to collect from a module has been specified already, calling this function again for the same module will overwrite the set of data to collect.

The collected data can be read out with GetMemoryLogData function.

This function allocates memory each time it is called. If there is not enough contiguous memory in the real time operating system space, an error will be returned.

The memory allocated by this function is not released until CloseMemoryLogBuffer function or ResetMemoryLog function is called or the WMX3 engine is closed. As an exception, the memory allocated by specifying LogApiLogInput as an argument
to this function will not be freed by ResetMemoryLog function.

See also Memory Log

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
