# wmx3Api::CyclicBuffer::Execute

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::Execute
- Execute
- wmx3Api::CyclicBuffer
- WMX3APIFUNC Execute(int axis, CyclicBufferSingleAxisOption *pOption = NULL);
- CyclicBuffer
- WMX3APIFUNC Execute(AxisSelection *pAxisSelection, CyclicBufferMultiAxisOption *pOption = NULL);

## Signatures

```cpp
WMX3APIFUNC Execute ( int axis , CyclicBufferSingleAxisOption * pOption = NULL )
```

```cpp
WMX3APIFUNC Execute ( AxisSelection * pAxisSelection , CyclicBufferMultiAxisOption * pOption = NULL )
```

## Overload 1

```cpp
WMX3APIFUNC Execute ( AxisSelection * pAxisSelection , CyclicBufferMultiAxisOption * pOption = NULL )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a070f5233707279e95eaecbe7533a2bf1

Start the execution of the cyclic position command buffer for multiple axes.

Parameters [in] pAxisSelection A pointer to a AxisSelection class that specifies the axes to start the execution of cyclic position commands. [in] pOption A pointer to a CyclicBufferMultiAxisOption class that contains execution options. If
no value is specified for this optional argument, the default options will be applied.

Remarks

This function is an overloaded function of Execute that starts the execution of the cyclic position command buffer for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC Execute ( int axis , CyclicBufferSingleAxisOption * pOption = NULL )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#afb8dad02e936dab92397f88c0f2b5607

Start the execution of the cyclic position command buffer for a single axis.

Parameters [in] axis The axis to start execution of cyclic position commands. [in] pOption A pointer to a CyclicBufferSingleAxisOption class that contains execution options. If no value is specified for this optional argument, the default
options will be applied.

Remarks

An axis that is currently executing cyclic position commands will have an OperationState of DirectControl .

If the cyclic position command buffer is empty or becomes empty, execution will resume automatically the next time that cyclic position command data is appended to the buffer as long as the axis is still in DirectControl .
