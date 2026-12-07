# wmx3Api::constants

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::constants
- constants
- maxSplineDimensions
- AdvancedMotionApi.h
- maxSplineChannel
- maxPathInterpolateAppendPoints
- maxPathInterpolateOutputs
- maxPathInterpolateDimensions
- max3DPathInterpolateDimensions
- maxPathIntplWithRotationAppendPoints
- maxPathIntplWithRotationChannel
- maxPathIntplLookaheadDimensions
- maxPathIntplLookaheadAppendPoints
- maxPathIntplLookaheadChannel
- maxPathIntplLookaheadOutputPerSegment
- maxPathIntplLookaheadSmoothingCycles
- maxPathIntplLookaheadAuxiliaryAxes
- maxEcamPoints
- maxEcamChannel
- maxApiBufferChannel
- ApiBufferApi.h
- maxApiBufferErrorLog
- maxDefaultApiBufferSize
- maxPitchErrorCompPoints
- CompensationApi.h
- maxPitchErrorCompFreePositionRangeMultiplier
- max2dPitchErrorCompPoints
- max2dPitchErrorCompChannel
- max2dPitchErrorCompFreePositionRangeMultiplier
- maxSizeSet2dPitchErrorCompValue
- maxFlightRecorderBufferSize
- CoreMotionApi.h
- maxInPosChannel
- maxSyncGroup
- maxTriggerEvents
- maxProfileUnsignedInput
- maxPvtAppendPoints
- maxPvtInterpolateAppendPoints
- maxPvtInterpolateAxes
- maxEvents
- EventApi.h
- maxBitArray
- maxHardwareTouchProbeLatchedValues
- maxTouchprobeChannel
- maxPsoChannel
- maxPsoData
- maxPsoIoEncSize
- maxPveloChannel
- maxPveloData
- maxPveloIoEncSize
- maxEventInputDataSize
- maxEventOutputDataSize
- maxEventConfigureOfModuleDataSize
- maxIoLogAddressSize
- IOApi.h
- maxIoLogFormatSize
- maxLogOutputIoInputByteSize
- maxLogOutputIoOutputByteSize
- maxLogBufferSampleSize
- LogApi.h
- maxLogChannel
- maxLogHeaderBytes
- maxLogHeaderLines
- maxLogDirSize
- maxLogFileNameSize
- maxLogDelimiterSize
- maxLogPrecision
- maxMemLogBufferSize
- maxMemLogChannel
- maxMemLogAxesSize
- maxMemLogDataSize
- maxMemLogIoInputByteSize
- maxMemLogIoOutputByteSize
- maxMemLogMDataByteSize
- maxMemLogTriggerEventSize
- maxPMAxes
- maxUserMemoryBytes
- maxUserMemoryReadWriteBytes
- maxUserMemoryLogAddressSize
- maxUserMemoryLogFormatSize
- maxLogOutputMDataByteSize
- maxAxes
- WMX3Api.h
- maxIoInSize
- maxIoOutSize
- moduleFileNameLen
- moduleNameLen
- moduleDescLen
- moduleLen
- maxDeviceName
- maxDevices
- maxInterrupts
- maxEventInterpolationAxes
- maxLogOutputDataSize

Source pages:
- namespacewmx3_api_1_1constants.html
- namespacewmx3_api_1_1constants.html
- namespacewmx3_api_1_1constants.html
- namespacewmx3_api_1_1constants.html
- namespacewmx3_api_1_1constants.html
- namespacewmx3_api_1_1constants.html
- namespacewmx3_api_1_1constants.html

## Overview

This namespace contains defined constants used by the library. Also see Constants .

## Data members

Part: 1/6

Data member: static const int maxSplineDimensions = 8
Description: The maximum number of axes in a spline interpolation (also see Advanced Motion Constants ).

Data member: static const int maxSplineChannel = 128
Description: The maximum number of spline execution channels (also see Advanced Motion Constants ).

Data member: static const int maxPathInterpolateAppendPoints = 512
Description: The maximum number of path interpolation points that may be appended to a path interpolation sequence with a single command (also see Advanced Motion Constants ).

Data member: static const int maxPathInterpolateOutputs = 512
Description: The maximum number of outputs that may be defined in a path interpolation sequence (also see Advanced Motion Constants ).

Data member: static const int maxPathInterpolateDimensions = 2
Description: The maximum number of axes that may be controlled by a path interpolation sequence (also see Advanced Motion Constants ).

Data member: static const int max3DPathInterpolateDimensions = 3
Description: The maximum number of axes that may be controlled by a 3D path interpolation sequence (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplWithRotationAppendPoints = 1024
Description: The maximum number of path interpolation points that may be appended to a path interpolation with rotation sequence by a single function call (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplWithRotationChannel = 128
Description: The maximum number of path interpolation with rotation channels (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplLookaheadDimensions = 6
Description: The maximum number of axes that may be controlled by a path interpolation with look ahead sequence (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplLookaheadAppendPoints = 1500
Description: The maximum number of path interpolation points that may be appended to a path interpolation with look ahead sequence by a single function call (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplLookaheadChannel = 128
Description: The maximum number of path interpolation with look ahead channels (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplLookaheadOutputPerSegment = 128
Description: The maximum number of outputs that may be defined per segment in a path interpolation with look ahead sequence (also see Advanced Motion Constants ).

Data member: static const int maxPathIntplLookaheadSmoothingCycles = 2000
Description: The maximum number of cycles of smoothing that can be applied to path interpolation with look ahead.

Data member: static const int maxPathIntplLookaheadAuxiliaryAxes = 3
Description: The maximum number of auxiliary axes per segment in a path interpolation with look ahead sequence.

Data member: static const int maxEcamPoints = 4096
Description: The maximum number of E-CAM points that may be defined per E-CAM channel (also see Advanced Motion Constants ).

Data member: static const int maxEcamChannel = 8
Description: The maximum number of E-CAM channels (also see Advanced Motion Constants ).

Part: 2/6

Data member: static const int maxApiBufferChannel = 255
Description: The maximum number of API buffer channels (also see API Buffer Constants ).

Data member: static const int maxApiBufferErrorLog = 10
Description: The maximum number of errors logged in the API buffer log (also see API Buffer Constants ).

Data member: static const int maxDefaultApiBufferSize = 524288
Description: The maximum default size of an API buffer channel (also see API Buffer Constants ).

Data member: static const int maxPitchErrorCompPoints = 1024
Description: The maximum number of pitch error compensation points per axis (also see Compensation Constants ).

Data member: static const int maxPitchErrorCompFreePositionRangeMultiplier = 40000
Description: The maximum range in free position mode of pitch error compensation as a multiple of the two closest pitch positions (also see Compensation Constants ).

Data member: static const int max2dPitchErrorCompPoints = 512
Description: The maximum number of two-dimensional pitch error compensation points per axis (also see Compensation Constants ).

Data member: static const int max2dPitchErrorCompChannel = 32
Description: The maximum number of two-dimensional pitch error compensation channels (also see Compensation Constants ).

Data member: static const int max2dPitchErrorCompFreePositionRangeMultiplier = 40000
Description: The maximum range in free position mode of two-dimensional pitch error compensation as a multiple of the two closest pitch positions (also see Compensation Constants ).

Data member: static const int maxSizeSet2dPitchErrorCompValue = 62
Description: Reserved (also see Compensation Constants ).

Data member: static const int maxFlightRecorderBufferSize = 5000
Description: The maximum number of cycles of data in the flight recorder (also see Core Motion Constants ).

Data member: static const int maxInPosChannel = 5
Description: The maximum number of in position signals for each axis (also see Core Motion Constants ).

Data member: static const int maxSyncGroup = 64
Description: The maximum number of sync groups (also see Core Motion Constants ).

Data member: static const int maxTriggerEvents = 8
Description: The maximum number of events per trigger motion that use trigger data (also see Core Motion Constants ).

Data member: static const unsigned long long int maxProfileUnsignedInput = 274877906943ULL
Description: The maximum input value for profile parameters such as velocity and acceleration (also see Core Motion Constants ).

Data member: static const int maxPvtAppendPoints = 4096
Description: The maximum number of PVT points that may be appended to a PVT sequence with a single command (also see Core Motion Constants ).

Data member: static const int maxPvtInterpolateAppendPoints = 2048
Description: The maximum number of PVT points that may be appended to a PVT interpolation sequence with a single command (also see Core Motion Constants ).

Data member: static const int maxPvtInterpolateAxes = 8
Description: The maximum number of axes that may be controlled by a PVT sequence (also see Core Motion Constants ).

Part: 3/6

Data member: static const int maxEvents = 512
Description: The maximum number of events that may be defined (also see Event Constants ).

Data member: static const int maxBitArray = 1024
Description: The maximum byte size of the bit array used for event execution (also see Event Constants ).

Data member: static const int maxHardwareTouchProbeLatchedValues = 256
Description: The maximum number of latched values per hardware touch probe (also see Event Constants ).

Data member: static const int maxTouchprobeChannel = 64
Description: The maximum number of software touch probe channels (also see Event Constants ).

Data member: static const int maxPsoChannel = 64
Description: The maximum number of position synchronous output channels (also see Event Constants ).

Data member: static const int maxPsoData = 128
Description: The maximum number of position synchronous output data points per channel (also see Event Constants ).

Data member: static const int maxPsoIoEncSize = 4
Description: The maximum number of bytes in the I/O encoder for positional synchronous output (also see Event Constants ).

Data member: static const int maxPveloChannel = 64
Description: The maximum number of planned velocity override channels (also see Event Constants ).

Data member: static const int maxPveloData = 20
Description: The maximum number of planned velocity override data points per channel (also see Event Constants ).

Data member: static const int maxPveloIoEncSize = 4
Description: The maximum number of bytes in the I/O encoder for planned velocity override (also see Event Constants ).

Data member: static const int maxEventInputDataSize = 8192
Description: The maximum size of the input data for an event in bytes (also see Event Constants ).

Data member: static const int maxEventOutputDataSize = 8192
Description: The maximum size of the output data for an event in bytes (also see Event Constants ).

Data member: static const int maxEventConfigureOfModuleDataSize = 8192
Description: Reserved (also see Event Constants ).

Data member: static const int maxIoLogAddressSize = 256
Description: The maximum number of contiguous segments of the I/O space for which log data can be collected at one time (also see I/O Constants ).

Data member: static const int maxIoLogFormatSize = 100
Description: The maximum number of contiguous segments of the I/O space for which formatted log data can be collected at one time (also see I/O Constants ).

Data member: static const int maxLogOutputIoInputByteSize = 128
Description: The maximum number of I/O input bytes that can be retrieved at one time using a derived class of LogOutput class. A byte is fully counted toward this limit even if only one bit of the byte is logged (also see I/O Constants ).

Part: 4/6

Data member: static const int maxLogOutputIoOutputByteSize = 128
Description: The maximum number of I/O output bytes that can be retrieved at one time using a derived class of LogOutput class. A byte is fully counted toward this limit even if only one bit of the byte is logged (also see I/O Constants ).

Data member: static const int maxLogBufferSampleSize = 80
Description: The maximum number of samples that can be stored in the log buffer before a buffer overflow occurs (also see Log Constants ).

Data member: static const int maxLogChannel = 16
Description: The number of log channels (also see Log Constants ).

Data member: static const int maxLogHeaderBytes = 4096
Description: The maximum number of bytes in the log header string (also see Log Constants ).

Data member: static const int maxLogHeaderLines = 2048
Description: The maximum number of lines in the log header string (also see Log Constants ).

Data member: static const int maxLogDirSize = 260
Description: The maximum number of characters in the log file directory (also see Log Constants ).

Data member: static const int maxLogFileNameSize = 260
Description: The maximum number of characters in the log file name (also see Log Constants ).

Data member: static const int maxLogDelimiterSize = 8
Description: The maximum number of characters in the log delimiter (also see Log Constants ).

Data member: static const int maxLogPrecision = 20
Description: The maximum value that can be specified for the precision parameter (the maximum number of subdecimal digits in the log output)(also see Log Constants ).

Data member: static const int maxMemLogBufferSize = 1024
Description: The buffer size of a memory log channel. Up to this many samples can be stored in the memory log buffer without being read before samples get overwritten (also see Log Constants ).

Data member: static const int maxMemLogChannel = 16
Description: The number of memory log channels (also see Log Constants ).

Data member: static const int maxMemLogAxesSize = 8
Description: The maximum number of axes that can be logged at once by the memory log (also see Log Constants ).

Data member: static const int maxMemLogDataSize = 100
Description: The maximum number of samples that may be read from the memory log at once (also see Log Constants ).

Data member: static const int maxMemLogIoInputByteSize = 128
Description: The maximum number of I/O input bytes that can be logged at once by the memory log. A byte is fully counted toward this limit even if only one bit of the byte is logged (also see Log Constants ).

Data member: static const int maxMemLogIoOutputByteSize = 128
Description: The maximum number of I/O output bytes that can be logged at once by the memory log. A byte is fully counted toward this limit even if only one bit of the byte is logged (also see Log Constants ).

Part: 5/6

Data member: static const int maxMemLogMDataByteSize = 128
Description: The maximum number of user memory bytes that can be logged at once by the memory log. A byte is fully counted toward this limit even if only one bit of the byte is logged (also see Log Constants ).

Data member: static const int maxMemLogTriggerEventSize = 32
Description: The maximum number of events that can be configured to trigger the memory data log (also see Log Constants ).

Data member: static const int maxPMAxes = 256
Description: The maximum number of PM motion axes (also see PM Motion Constants ).

Data member: static const int maxUserMemoryBytes = 1024*2480
Description: The maximum number of bytes in the user memory space (also see User Memory Constants ).

Data member: static const int maxUserMemoryReadWriteBytes = 1024*248
Description: The maximum number of bytes that can be written to or read from the user memory from one function call (also see User Memory Constants ).

Data member: static const int maxUserMemoryLogAddressSize = 1500
Description: The maximum number of contiguous segments of the user memory space for which log data can be collected at one time, and also the maximum number of byte addresses that can be occupied by these contiguous segments (byte addresses
that overlap among two or more sections are counted separately for each section) (also see User Memory Constants ).

Data member: static const int maxUserMemoryLogFormatSize = 100
Description: The maximum number of contiguous segments of the user memory space for which formatted log data can be collected at one time (also see User Memory Constants ).

Data member: static const int maxLogOutputMDataByteSize = 128
Description: The maximum number of user memory bytes that can be retrieved at one time using a derived class of LogOutput class. A byte is fully counted toward this limit even if only one bit of the byte is logged (also see User Memory
Constants ).

Data member: static const int maxAxes = 128
Description: The maximum number of axes that can be controlled (also see Base Constants ).

Data member: static const int maxIoInSize = 8000
Description: The maximum number of I/O input bytes (also see Base Constants ).

Data member: static const int maxIoOutSize = 8000
Description: The maximum number of I/O output bytes (also see Base Constants ).

Data member: static const int moduleFileNameLen = 32
Description: The maximum number of characters in the file name of a module (also see Base Constants ).

Data member: static const int moduleNameLen = 16
Description: The maximum number of characters in the name of a module (also see Base Constants ).

Data member: static const int moduleDescLen = 512
Description: The maximum number of characters in the description of a module (also see Base Constants ).

Data member: static const int moduleLen = 64
Description: The maximum number of modules (also see Base Constants ).

Part: 6/6

Data member: static const int maxDeviceName = 64
Description: The maximum number of characters in the device name (also see Base Constants ).

Data member: static const int maxDevices = 256
Description: The maximum number of devices that can run concurrently (also see Base Constants ).

Data member: static const int maxInterrupts = 2
Description: The maximum number of interrupts (cyclic handlers) that can run on the engine (also see Base Constants ).

Data member: static const int maxEventInterpolationAxes = 8
Description: The maximum number of axes that may be commanded by certain events that execute interpolation commands (also see Base Constants ).

Data member: static const int maxLogOutputDataSize = 100
Description: The maximum number of log data that can be retrieved at one time using a derived class of LogOutput class (also see Base Constants ).

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../../illustrations/doxygen.png)](../../../illustrations/doxygen.png)

doxygen.png
