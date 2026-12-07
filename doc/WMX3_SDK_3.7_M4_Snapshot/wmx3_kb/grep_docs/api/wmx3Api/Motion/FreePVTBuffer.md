# wmx3Api::Motion::FreePVTBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::FreePVTBuffer
- FreePVTBuffer
- WMX3APIFUNC FreePVTBuffer(int axis);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC FreePVTBuffer ( int axis )
```

## Documentation

```cpp
WMX3APIFUNC FreePVTBuffer ( int axis )
```

Source: classwmx3_api_1_1_motion.html#a92b403284ac934c3315aac207ed5920a

Free PVT buffer memory for an axis.

Parameters [in] axis The axis to free the buffer memory.

Remarks

This function frees the buffer memory that has been allocated with the CreatePVTBuffer function. This allows CreatePVTBuffer to be called again to allocate a different amount of memory.

It is not necessary to call this function before exiting the program, as any allocated memory is automatically freed when the WMX3 engine closes.

The freed memory, after a brief delay, will become available for the system to use for another purpose.
