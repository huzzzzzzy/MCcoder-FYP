# wmx3Api::Motion::CreatePVTBuffer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::CreatePVTBuffer
- CreatePVTBuffer
- WMX3APIFUNC CreatePVTBuffer(int axis, unsigned int points);
- wmx3Api::Motion
- Motion

## Signatures

```cpp
WMX3APIFUNC CreatePVTBuffer ( int axis , unsigned int points )
```

## Documentation

```cpp
WMX3APIFUNC CreatePVTBuffer ( int axis , unsigned int points )
```

Source: classwmx3_api_1_1_motion.html#aca0d46671b236de6b813d8a524ebfc4e

Allocate buffer memory to an axis for the execution of PVT motion commands.

Parameters [in] axis The axis to allocate the buffer memory. [in] points The number of points to allocate memory for. Each PVT, PT, VT, or AT point occupies one point in the memory.

Remarks

When the WMX3 engine is started, no memory is allocated for the execution of PVT motion commands. This function allocates memory to execute the following PVT motion commands:

StartPVT StartPVT (Interpolation) StartPT StartVT StartAT

If any of the above commands are called before this function, a default buffer memory for maxPvtAppendPoints will be allocated. If the memory allocation fails, or if more than maxPvtAppendPoints points are specified, the PVT motion command
will return an error. To execute a PVT motion command with more than maxPvtAppendPoints points, this function must be called beforehand, specifying the required number of points.

For StartPVT (Interpolation) , buffer memory must be separately allocated for all interpolating axes.

Allocating buffer memory space is an operation that can fail due to lack of memory space or fragmentation of memory. For deterministic operation, this function should be called during initialization to allocate memory for all axes that will
potentially execute a PVT motion command.

The maximum size of the PVT buffer memory space of each axis is 2GB-1Byte (2147483647 bytes). Specifying a larger size will cause this function to return the RequestedBufferTooLarge error.

It is not necessary to call this function again after buffer memory has been allocated once. (When the WMX3 engine is restarted, this function must be called again to allocate buffer memory.)

Buffer memory that has been allocated can be freed using the FreePVTBuffer function. After freeing the PVT buffer memory of an axis, this function can be called again to reallocate a different amount of buffer memory.

It is not necessary to free allocated memory using FreePVTBuffer before exiting the program. Any allocated memory is automatically freed when the WMX3 engine is closed.

The GetPVTBufferPoints function can be used to find the amount of PVT buffer memory currently allocated to an axis.

The GetPVTBytesPerPoint function can be used to convert the buffer memory size from points to bytes.

See also PVT Command
