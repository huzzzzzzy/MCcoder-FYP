# wmx3Api::CyclicBuffer::Abort

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::Abort
- Abort
- wmx3Api::CyclicBuffer
- WMX3APIFUNC Abort(int axis);
- CyclicBuffer
- WMX3APIFUNC Abort(AxisSelection *pAxisSelection);

## Signatures

```cpp
WMX3APIFUNC Abort ( int axis )
```

```cpp
WMX3APIFUNC Abort ( AxisSelection * pAxisSelection )
```

## Overload 1

```cpp
WMX3APIFUNC Abort ( AxisSelection * pAxisSelection )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#ab17844b7112d7fbcb0958cd7b63dc937

Stop execution of the cyclic position command buffer of multiple axes and clear the buffer.

Parameters [in] pAxisSelection A pointer to a AxisSelection class that specifies the axes to stop the execution of cyclic position commands.

Remarks

This function is an overloaded function of Abort that stops the execution of the cyclic position command buffer for multiple axes.

## Overload 2

```cpp
WMX3APIFUNC Abort ( int axis )
```

Source: classwmx3_api_1_1_cyclic_buffer.html#ab82e9b4241a3de1f87cfdaf10755745c

Stop execution of the cyclic position command buffer of an axis and clear the buffer.

Parameters [in] axis The axis to stop the execution of cyclic position commands.

Remarks

An axis that stops executing cyclic position commands will return to the Idle state. The command velocity of the axis will suddenly become 0.

Any remaining position commands in the buffer will be cleared.
