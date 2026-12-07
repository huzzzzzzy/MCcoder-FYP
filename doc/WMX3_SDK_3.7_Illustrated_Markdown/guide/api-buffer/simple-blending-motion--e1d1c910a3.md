# Simple Blending Motion

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Blending Motion > Simple Blending Motion
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__b_l_e_n_d_i_n_g__s_e_c1.html

## Simple Blending Motion

The basic steps in executing blending motion using the API buffer is as follows:

Execute a linear or circular interpolation. Wait until deceleration starts for the linear or circular interpolation. This is typically near the end of the interpolation. Execute the next linear or circular interpolation. Because the
previous interpolation has not finished yet, the next interpolation will be executed as a blending type override. Repeat steps 2 and 3 until the end of the path.

Depending on the size of the API buffer and the number of linear and circular interpolations in the motion, it may be necessary to wait for commands to be executed when the buffer becomes full. When adding the linear or circular
interpolation to the API buffer, check for the CommandQueueIsFull error. When this error is returned, have the calling thread sleep for a period (or continually check the freeSize until there is enough free space in the buffer) and then
attempt to add the same linear or circular interpolation to the API buffer again.

## Blending Motion Example

The following is a sample code that executes the above steps for a sequence of four linear interpolations.

```cpp
Motion::LinearIntplCommand lin;
ApiBufferCondition cond;

//Create the API buffer
wmxlib_ApiBuffer->CreateApiBuffer(0, 5, SizeUnit::Megabyte);

//Start recording the API buffer sequence
wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//First linear interpolation (0, 0) -> (10000, 0)
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 10000;
lin.profile.acc = 40000;
lin.profile.dec = 40000;
lin.target[0] = 10000;
lin.target[1] = 0;
wmxlib_CoreMotion->motion->StartLinearIntplPos(&lin);

//Wait until the first linear interpolation starts deceleration
cond.bufferConditionType = ApiBufferConditionType::DecelerationStarted;
cond.arg.decelerationStarted.axis = 0;
wmxlib_ApiBuffer->Wait(&cond);

//Second linear interpolation (10000, 0) -> (10000, 10000)
lin.target[0] = 10000;
lin.target[1] = 10000;
wmxlib_CoreMotion->motion->StartLinearIntplPos(&lin);

//Wait until the second linear interpolation starts deceleration
cond.bufferConditionType = ApiBufferConditionType::DecelerationStarted;
cond.arg.decelerationStarted.axis = 0;
wmxlib_ApiBuffer->Wait(&cond);

//Third linear interpolation (10000, 10000) -> (0, 10000)
lin.target[0] = 0;
lin.target[1] = 10000;
wmxlib_CoreMotion->motion->StartLinearIntplPos(&lin);

//Wait until the third linear interpolation starts deceleration
cond.bufferConditionType = ApiBufferConditionType::DecelerationStarted;
cond.arg.decelerationStarted.axis = 0;
wmxlib_ApiBuffer->Wait(&cond);

//Fourth linear interpolation (0, 10000) -> (0, 0)
lin.target[0] = 0;
lin.target[1] = 0;
wmxlib_CoreMotion->motion->StartLinearIntplPos(&lin);

//End recording the API buffer sequence
wmxlib_ApiBuffer->EndRecordBufferChannel();

//Execute the API buffer sequence
wmxlib_ApiBuffer->Execute(0);
```

The following plots show the two-dimensional trajectory and the velocity of each axis when the above sequence is executed.

This method executes a next linear interpolation in the sequence when deceleration starts for the currently executing linear interpolation. If the profile deceleration is increased, the deceleration starts later along the linear
interpolation, and the corner trajectory will be less rounded. The following plots show the two-dimensional trajectory and the velocity of each axis when the above sequence is executed with twice the profile deceleration.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_ABB\_SEC1\_image0.png](../../illustrations/WMXDOC_FUNC_ABB_SEC1_image0.png)](../../illustrations/WMXDOC_FUNC_ABB_SEC1_image0.png)

WMXDOC\_FUNC\_ABB\_SEC1\_image0.png

[![WMXDOC\_FUNC\_ABB\_SEC1\_image1.png](../../illustrations/WMXDOC_FUNC_ABB_SEC1_image1.png)](../../illustrations/WMXDOC_FUNC_ABB_SEC1_image1.png)

WMXDOC\_FUNC\_ABB\_SEC1\_image1.png
