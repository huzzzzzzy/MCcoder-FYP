# wmx3Api::CyclicBuffer::ExecQuickStop

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::ExecQuickStop
- ExecQuickStop
- wmx3Api::CyclicBuffer
- CyclicBuffer

## Signatures

```cpp
WMX3APIFUNC ExecQuickStop ( int axis )
```

```cpp
WMX3APIFUNC ExecQuickStop ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC ExecQuickStop ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a9a0e5140a655923c3e15479c96c34fef

Stop execution of the cyclic position command buffer of multiple axes and decelerate the axes to a stop using the quick stop deceleration.

Parameters [in] pAxisSelection A pointer to a AxisSelection class that specifies the axes to stop the execution of cyclic position commands.

Remarks

This function is an overloaded function of ExecQuickStop that stops the execution of the cyclic position command buffer for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC ExecQuickStop ( int axis )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#abcdcdb7834dadebd7d9b0ef517072f7c

Stop execution of the cyclic position command buffer of an axis and decelerate the axis to a stop using the quick stop deceleration.

Parameters [in] axis The axis to stop the execution of cyclic position commands.

Remarks

The specified axis will stop executing the cyclic position command and decelerate from its current velocity using the Quick Stop Dec parameter. After the quick stop finishes, the axis will be in the Idle state.

Any remaining position commands in the buffer will be cleared.
