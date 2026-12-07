# wmx3Api::CyclicBuffer::GetStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::GetStatus
- GetStatus
- wmx3Api::CyclicBuffer
- WMX3APIFUNC GetStatus(int axis, CyclicBufferSingleAxisStatus *pStatus);
- CyclicBuffer
- WMX3APIFUNC GetStatus(AxisSelection *pAxisSelection, CyclicBufferMultiAxisStatus *pStatus);

## Signatures

```cpp
WMX3APIFUNC GetStatus ( int axis , CyclicBufferSingleAxisStatus * pStatus )
```

```cpp
WMX3APIFUNC GetStatus ( AxisSelection * pAxisSelection , CyclicBufferMultiAxisStatus * pStatus )
```

## Overload 1

```cpp
WMX3APIFUNC GetStatus ( AxisSelection * pAxisSelection , CyclicBufferMultiAxisStatus * pStatus )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a439202f063742db8ff3b13c9dee8b948

Get the cyclic position command buffer status of the specified axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class that specifies the axes to get the statuses of. [out] pStatus A pointer to a CyclicBufferMultiAxisStatus class which will return the cyclic position command buffer statuses
of the specified axes.

Remarks

This function is an overloaded function of the GetStatus function that obtains the cyclic position command buffer status of multiple axes.

The axes to retrieve the statuses are specified using the pAxisSelection argument. The returned pStatus structure will contain the statuses in the same layout as the pAxisSelection argument, and not in the indices of the axis numbers. For
example, if pAxisSelection.axisCount = 2, pAxisSelection.axis[0] = 10, and pAxisSelection.axis[1] = 20, then pStatus.status[0] will contain the status of axis 10 and pStatus.status[1] will contain the status of axis 20.

## Overload 2

```cpp
WMX3APIFUNC GetStatus ( int axis , CyclicBufferSingleAxisStatus * pStatus )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a39cdbf9d22f6d2d3ed9452d04bc3109f

Get the cyclic position command buffer status of the specified axis.

Parameters [in] axis The axis to get the status of. [out] pStatus A pointer to a CyclicBufferSingleAxisStatus class which will return the cyclic position command buffer status of the specified axis.

Remarks

This function retrieves the cyclic position command buffer status of one axis.
