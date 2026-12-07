# Executing Functions in the API Buffer

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Basic Operation > Executing Functions in the API Buffer
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__b_a_s_i_c__s_e_c2.html

## Executing Functions in the API Buffer

After recording a sequence of function calls to the API buffer, the Execute function can be called to execute the functions in the buffer. The API buffer can be executed even while recording (before calling EndRecordBufferChannel ), in
which case additional functions can be dynamically added to the buffer as it executes.

After calling Execute , functions in the API buffer are rapidly executed in order. To pause the execution of the API buffer until a motion command finishes, add Wait functions between the motion command functions. The Wait function will
pause the execution of the API buffer until the specified axis is in the Idle state.

## Executing Functions Example

For example, the following sequence will cause the API buffer execute all three position commands at nearly the same time.

```cpp
wmx3Api::Motion::PosCommand pos;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//Add a position command to the API buffer
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 10000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Add another position command to the API buffer
pos.axis = 1;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Add a third position command to the API buffer
pos.axis = 2;
wmxlib_CoreMotion->motion->StartMov(&pos);

wmxlib_ApiBuffer->EndRecordBufferChannel();

wmxlib_ApiBuffer->Execute(0);
```

The following sequence will cause the API buffer to execute the position commands in sequence one after the other.

```cpp
wmx3Api::Motion::PosCommand pos;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//Add a position command to the API buffer
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 10000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Wait for axis 0 position command to finish
wmxlib_ApiBuffer->Wait(0);

//Add another position command to the API buffer
pos.axis = 1;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Wait for axis 1 position command to finish
wmxlib_ApiBuffer->Wait(1);

//Add a third position command to the API buffer
pos.axis = 2;
wmxlib_CoreMotion->motion->StartMov(&pos);

wmxlib_ApiBuffer->EndRecordBufferChannel();

wmxlib_ApiBuffer->Execute(0);
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
