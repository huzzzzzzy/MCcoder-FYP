# Adding Functions to the API Buffer

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Basic Operation > Adding Functions to the API Buffer
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__b_a_s_i_c__s_e_c1.html

## Adding Functions to the API Buffer

To add a function to the API buffer, call the StartRecordBufferChannel function passing in the channel of the API buffer. After this function succeeds, subsequent API calls from the device that called this function will be added to the API
buffer instead of being executed. API calls from other devices (other WMX3Api objects that called the CreateDevice function) are not affected. Often, a device dedicated solely for adding functions to the API buffer should be created, as
devices that are also used for other purposes may inadvertently add function data to the API buffer if they call API functions while recording.

To stop adding functions to the API buffer, call the EndRecordBufferChannel function. After this function succeeds, subsequent API calls from the device that called this function will be executed normally instead of being addded to an API
buffer channel.

## Adding Functions Example

The following code adds a couple of API functions to the API buffer.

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

wmxlib_ApiBuffer->EndRecordBufferChannel();
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
