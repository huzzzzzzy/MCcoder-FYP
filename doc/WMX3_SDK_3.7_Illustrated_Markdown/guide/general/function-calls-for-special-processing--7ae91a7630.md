# Function Calls for Special Processing

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: General Programming Guideline > Function Calls with Specific Properties > Function Calls for Special Processing
Scope: programming
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__s_p_e_c_i_a_l.html

## Function Calls for Special Processing

Most API function in the WMX3 library are processed by the API process thread (see Devices ). However, a few API functions are not processed by the API process thread. These API functions may have special properties when used with certain
functions. For example, the GetStatistic function will be unable to obtain statistics data for these functions.

The following are special processing functions.

StartEngine RestartEngine StopEngine CreateDevice CloseDevice GetDeviceID AutoQuitWithoutActiveDev SetWatchdog GetWatchdog ResetWatchdogTimer SetStatistic GetStatistic GetAllDevices SetDeviceName GetDeviceName RecordWindowsUpdates
CompareWindowsUpdates IO::SetOutBitEx IO::SetOutByteEx IO::SetOutBytesEx IO::SetOutBitsEx IO::SetOutAnalogDataCharEx IO::SetOutAnalogDataUCharEx IO::SetOutAnalogDataShortEx IO::SetOutAnalogDataUShortEx IO::SetOutAnalogDataIntEx
IO::SetOutAnalogDataUIntEx IO::GetInBitEx IO::GetInByteEx IO::GetInBytesEx IO::GetInAnalogDataCharEx IO::GetInAnalogDataUCharEx IO::GetInAnalogDataShortEx IO::GetInAnalogDataUShortEx IO::GetInAnalogDataIntEx IO::GetInAnalogDataUIntEx
IO::GetOutBitEx IO::GetOutByteEx IO::GetOutBytesEx IO::GetOutAnalogDataCharEx IO::GetOutAnalogDataUCharEx IO::GetOutAnalogDataShortEx IO::GetOutAnalogDataUShortEx IO::GetOutAnalogDataIntEx IO::GetOutAnalogDataUIntEx UserMemory::SetMBitEx
UserMemory::SetMByteEx UserMemory::SetMBytesEx UserMemory::SetMBitsEx UserMemory::SetMAnalogDataCharEx UserMemory::SetMAnalogDataUCharEx UserMemory::SetMAnalogDataShortEx UserMemory::SetMAnalogDataUShortEx UserMemory::SetMAnalogDataIntEx
UserMemory::SetMAnalogDataUIntEx UserMemory::GetMBitEx UserMemory::GetMByteEx UserMemory::GetMBytesEx UserMemory::GetMAnalogDataCharEx UserMemory::GetMAnalogDataUCharEx UserMemory::GetMAnalogDataShortEx UserMemory::GetMAnalogDataUShortEx
UserMemory::GetMAnalogDataIntEx UserMemory::GetMAnalogDataUIntEx UserMemory::GetUserMemoryAddress Log::GetMemoryLogData ApiBuffer::CreateApiBuffer ApiBuffer::FreeApiBuffer ApiBuffer::StartRecordBufferChannel
ApiBuffer::EndRecordBufferChannel ApiBuffer::GetRecordingBufferChannel ApiBuffer::GetStatus CyclicBuffer::AddCommand CyclicBuffer::Execute CyclicBuffer::Abort CyclicBuffer::GetStatus Config::Export Config::Import Config::GetAndExportAll
Config::ImportAndSetAll ErrorToString (of each module)

Functions that are normally processed by the API process thread may return certain errors before the data is passed to the API process threads. For example, if a device has not been created with the CreateDevice function, most API functions
will return the DeviceIsNull error without passing the data to the API process threads. These API function calls may also not be supported by certain functions such as GetStatistic .

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
