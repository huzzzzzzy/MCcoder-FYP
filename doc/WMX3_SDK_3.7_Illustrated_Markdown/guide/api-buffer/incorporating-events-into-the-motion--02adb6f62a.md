# Incorporating Events Into the Motion

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Blending Motion > Incorporating Events Into the Motion
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__b_l_e_n_d_i_n_g__s_e_c2.html

## Incorporating Events Into the Motion

Any other API function can be incorporated into the API buffer sequence to execute more complex motion logic. For example, events can be used to set an I/O output bit to high at a particular position along a linear or circular
interpolation, and then set the same I/O output bit to low at another position along the linear or circular interpolation.

## Blending Motion with Events Example

The following is a sample code that modifies the above example to add two events to set the I/O output 0.0 to high between positions (8000, 10000) and (3000, 10000).

```cpp
EventControl::Event evt;
Motion::LinearIntplCommand lin;
ApiBufferCondition cond;
unsigned int id;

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

//Set event 0 to set output 0.0 to 1 at position (8000, 10000)
evt.enabled = 1;
evt.inputFunction = EventControl::EventInputFunction::CompletedDistance;
evt.input.completedDistance.axis = 0;
evt.input.completedDistance.distance = 2000;
evt.outputFunction = EventControl::EventOutputFunction::SetIOOutBit;
evt.output.setIOOutBit.bitAddress = 0;
evt.output.setIOOutBit.byteAddress = 0;
evt.output.setIOOutBit.invert = 0;
evt.output.setIOOutBit.singleShot = 1; //Automatically clear the event after it is finished
evt.output.setIOOutBit.disableAfterActivate = 0;
evt.output.setIOOutBit.setOffState = 0;
wmxlib_EventControl->SetEvent(&id, &evt, 0);

//Set event 1 to set output 0.0 to 0 at position (3000, 10000)
evt.enabled = 1;
evt.inputFunction = EventControl::EventInputFunction::CompletedDistance;
evt.input.completedDistance.axis = 0;
evt.input.completedDistance.distance = 7000;
evt.outputFunction = EventControl::EventOutputFunction::SetIOOutBit;
evt.output.setIOOutBit.bitAddress = 0;
evt.output.setIOOutBit.byteAddress = 0;
evt.output.setIOOutBit.invert = 1; //Set the output bit low
evt.output.setIOOutBit.singleShot = 1; //Automatically clear the event after it is finished
evt.output.setIOOutBit.disableAfterActivate = 0;
evt.output.setIOOutBit.setOffState = 0;
wmxlib_EventControl->SetEvent(&id, &evt, 1);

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

The following plots show the two-dimensional trajectory and the velocity of each axis when the above sequence is executed. The region where the I/O output is set high is labeled.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_ABB\_SEC2\_image0.png](../../illustrations/WMXDOC_FUNC_ABB_SEC2_image0.png)](../../illustrations/WMXDOC_FUNC_ABB_SEC2_image0.png)

WMXDOC\_FUNC\_ABB\_SEC2\_image0.png
