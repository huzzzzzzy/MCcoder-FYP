# Using the Wait Function

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Advanced Operation > Using the Wait Function
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__a_d_v_a_n_c_e_d__s_e_c2.html

## Using the Wait Function

In addition to the single axis Wait function that was discussed in Basic Operation , there are two other Wait functions that pause the execution of the API buffer.

The Wait function with a AxisSelection argument will pause the execution of the API buffer until the specified set of axes are all in the Idle operation state at the same time.

The Wait function with a ApiBufferCondition argument will pause the execution of the API buffer until a more complex condition has been satisfied. One common application of this Wait function is to wait until the axis has almost finished
the execution of its current motion command, and then override the motion command with another motion command so that the axis does not stop between the two motion commands. The ApiBufferCondition in this case might have the RemainingTime
condition with a time of 2~4ms.

## Wait Example

The following code will generate a complex velocity profile of an axis by timing override position commands ~3ms before the previous position command finishes.

```cpp
wmx3Api::Motion::PosCommand pos;
wmx3Api::ApiBufferCondition cond;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//Add a position command to the API buffer
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 10000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;
pos.profile.endVelocity = 10000;
pos.target = 15000;
wmxlib_CoreMotion->motion->StartPos(&pos);

//Wait for position command to have 3ms remaining time
cond.bufferConditionType = ApiBufferConditionType::RemainingTime;
cond.arg.remainingTime.axis = 0;
cond.arg.remainingTime.timeMilliseconds = 3;
wmxlib_ApiBuffer->Wait(&cond);

//Add a position command to the API buffer
pos.profile.velocity = 20000;
pos.profile.endVelocity = 20000;
pos.target = 50000;
wmxlib_CoreMotion->motion->StartPos(&pos);

//Wait for position command to have 3ms remaining time
wmxlib_ApiBuffer->Wait(&cond);

//Add a position command to the API buffer
pos.profile.velocity = 40000;
pos.profile.acc = 20000;
pos.profile.dec = 20000;
pos.profile.endVelocity = 0;
pos.target = 160000;
wmxlib_CoreMotion->motion->StartPos(&pos);

wmxlib_ApiBuffer->EndRecordBufferChannel();

wmxlib_ApiBuffer->Execute(0);
```

The following plots show the position and velocity of the axis when the above code is executed.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_APB\_ADVANCED\_image0.png](../../illustrations/WMXDOC_FUNC_APB_ADVANCED_image0.png)](../../illustrations/WMXDOC_FUNC_APB_ADVANCED_image0.png)

WMXDOC\_FUNC\_APB\_ADVANCED\_image0.png
