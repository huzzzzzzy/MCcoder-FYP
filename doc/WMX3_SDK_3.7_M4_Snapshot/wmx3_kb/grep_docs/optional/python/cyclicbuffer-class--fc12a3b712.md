# CyclicBuffer Class

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: General Programming Guideline > Supplemental Information > C++ and Python Library Differences > PythonAPI Function Correspondence Table > CyclicBuffer Class
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__p_y_r__m_e_t_h_o_d__c_y_c_l_i_c_b_u_f_f_e_r.html

|  |  |  |
| --- | --- | --- |
|  | | |
| Function | C++ | static WMX3APIFUNC ErrorToString(int errCode, char \*pString, unsigned int size); |
| Python | def ErrorToString(errCode) |
| Returns | Type | string |
| Value | error string |
| Remarks |  | |
|  | | |
| Function | C++ | static WMX3APIFUNC ErrorToString(int errCode, wchar\_t \*pString, unsigned int size); |
| Python |  |
| Returns | Type |  |
| Value |  |
| Remarks |  | |
|  | | |
| Function | C++ | static WMX3APIFUNC ApiLogToString(unsigned char \*pLogData, unsigned int logDataSize, char \*pString, unsigned int size); |
| Python | def ApiLogToString(pLogData, logDataSize) |
| Returns | Type | string |
| Value | API log string |
| Remarks |  | |
|  | | |
| Function | C++ | static WMX3APIFUNC ApiLogToString(unsigned char \*pLogData, unsigned int logDataSize, wchar\_t \*pString, unsigned int size); |
| Python |  |
| Returns | Type |  |
| Value |  |
| Remarks |  | |
|  | | |
| Function | C++ | static WMX3APIFUNC GetLibVersion(int \*pMajorVersion, int \*pMinorVersion, int \*pRevisionVersion, int \*pFixVersion); |
| Python | def GetLibVersion() |
| Returns | Type | tuple |
| Value | - 0 : int - error code - 1 : int - MajorVersion - 2 : int - MinorVersion - 3 : int - RevisionVersion - 4 : int - FixVersion |
| Remarks |  | |
|  | | |
| Function | C++ | bool IsDeviceValid(); |
| Python | def IsDeviceValid() |
| Returns | Type | bool |
| Value | Whether the device is alive |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC GetVersion(int \*pMajorVersion, int \*pMinorVersion, int \*pRevisionVersion, int \*pFixVersion); |
| Python | def GetVersion() |
| Returns | Type | tuple |
| Value | - 0 : int - error code - 1 : int - MajorVersion - 2 : int - MinorVersion - 3 : int - RevisionVersion - 4 : int - FixVersion |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC OpenCyclicBuffer(int axis, unsigned int buffSize); |
| Python | def OpenCyclicBuffer(axis, buffSize) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC OpenCyclicBuffer(AxisSelection \*pAxisSelection, unsigned int buffSize); |
| Python | def OpenCyclicBuffer\_AxisSel(pAxisSelection, buffSize) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC OpenCyclicBuffer(int axis, unsigned int buffSize, SizeUnit::T sizeUnit); |
| Python | def OpenCyclicBuffer(axis, buffSize, sizeUnit) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC OpenCyclicBuffer(AxisSelection \*pAxisSelection, unsigned int buffSize, SizeUnit::T sizeUnit); |
| Python | def OpenCyclicBuffer\_AxisSel(pAxisSelection, buffSize, sizeUnit) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC CloseCyclicBuffer(int axis); |
| Python | def CloseCyclicBuffer(axis) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC CloseCyclicBuffer(AxisSelection \*pAxisSelection); |
| Python | def CloseCyclicBuffer\_AxisSel(pAxisSelection) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC AddCommand(int axis, CyclicBufferSingleAxisCommand \*pCmd); |
| Python | def AddCommand(axis, pCmd) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC AddCommand(int axis, CyclicBufferSingleAxisCommand \*pCmd, int count); |
| Python | def AddCommand(axis, pCmd, count) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC AddCommand(AxisSelection \*pAxisSelection, CyclicBufferMultiAxisCommands \*pCmds); |
| Python | def AddCommand\_AxisSel(pAxisSelection, pCmds) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC AddCommand(AxisSelection \*pAxisSelection, CyclicBufferMultiAxisCommands \*pCmds, int count); |
| Python | def AddCommand\_AxisSel(pAxisSelection, pCmds, count) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC Execute(int axis, CyclicBufferSingleAxisOption \*pOption = NULL); |
| Python | - def Execute(axis) - def Execute(axis, pOption) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC Execute(AxisSelection \*pAxisSelection, CyclicBufferMultiAxisOption \*pOption = NULL); |
| Python | - def Execute\_AxisSel(pAxisSelection) - def Execute\_AxisSel(pAxisSelection, pOption) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC Abort(int axis); |
| Python | def Abort(axis) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC Abort(AxisSelection \*pAxisSelection); |
| Python | def Abort\_AxisSel(pAxisSelection) |
| Returns | Type | int |
| Value | error code |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC GetStatus(int axis, CyclicBufferSingleAxisStatus \*pStatus); |
| Python | def GetStatus(axis) |
| Returns | Type | tuple |
| Value | - 0 : int - error code - 1 : CyclicBufferSingleAxisStatus - status |
| Remarks |  | |
|  | | |
| Function | C++ | WMX3APIFUNC GetStatus(AxisSelection \*pAxisSelection, CyclicBufferMultiAxisStatus \*pStatus); |
| Python | def GetStatus\_AxisSel(pAxisSelection) |
| Returns | Type | tuple |
| Value | - 0 : int - error code - 1 : CyclicBufferMultiAxisStatus - status |
| Remarks |  | |
|  | | |
