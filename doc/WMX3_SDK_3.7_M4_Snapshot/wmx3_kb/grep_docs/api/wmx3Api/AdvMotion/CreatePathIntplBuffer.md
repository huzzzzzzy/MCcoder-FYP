# wmx3Api::AdvMotion::CreatePathIntplBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::CreatePathIntplBuffer
- CreatePathIntplBuffer
- WMX3APIFUNC CreatePathIntplBuffer(int axis, unsigned int points);
- wmx3Api::AdvMotion

## Signatures

```cpp
WMX3APIFUNC CreatePathIntplBuffer ( int axis , unsigned int points )
```

## Documentation

```cpp
WMX3APIFUNC CreatePathIntplBuffer ( int axis , unsigned int points )
```

Source: classwmx3_api_1_1_adv_motion.html#a4ef6014a9f5e0f7f1880c0b78b655b21

Allocate buffer memory to an axis for the execution of path interpolation commands.

Parameters [in] axis The axis to allocate the buffer memory. [in] points The number of points to allocate memory for. Each path interpolation segment and each circular interpolation segment inserted by auto smoothing occupies one point in
the memory.

Remarks

When the WMX3 engine is started, no memory is allocated for the execution of path interpolation commands. This function allocates memory to execute the following path interpolation commands:

StartPathIntplPos StartPathIntplMov StartPathIntpl3DPos StartPathIntpl3DMov

If any of the above commands are called before this function, a default buffer memory for maxPathInterpolateAppendPoints will be allocated. If the memory allocation fails, or if more than maxPathInterpolateAppendPoints points are specified,
the path interpolation command will return an error. To execute a path interpolation command with more than maxPathInterpolateAppendPoints points, this function must be called beforehand, specifying the required number of points.

The buffer memory allocated to the axis assigned to axis[0] of the path interpolation command will be used to execute the path interpolation. The buffer memory of the remaining interpolation axes are not used.

Allocating buffer memory space is an operation that can fail due to lack of memory space or fragmentation of memory. For deterministic operation, this function should be called during initialization to allocate memory for all axes that will
potentially be the first axis of a path interpolation motion command.

The maximum size of the path interpolation buffer memory space of each axis is 2GB-1Byte (2147483647 bytes). Specifying a larger size will cause this function to return the RequestedBufferTooLarge error.

It is not necessary to call this function again after buffer memory has been allocated once. (When the WMX3 engine is restarted, this function must be called again to allocate buffer memory.)

Buffer memory that has been allocated can be freed using the FreePathIntplBuffer function. After freeing the path interpolation buffer memory of an axis, this function can be called again to reallocate a different amount of buffer memory.

It is not necessary to free allocated memory using FreePathIntplBuffer before exiting the program. Any allocated memory is automatically freed when the WMX3 engine is closed.

The GetPathIntplBufferPoints function can be used to find the amount of path interpolation buffer memory currently allocated to an axis.

The GetPathIntplBytesPerPoint function can be used to convert the buffer memory size from points to bytes.

See also Path Interpolation
