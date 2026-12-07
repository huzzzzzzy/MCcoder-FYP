# Flow Control

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Advanced Operation > Flow Control
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__a_d_v_a_n_c_e_d__s_e_c4.html

## Flow Control

Several functions in the API buffer provide simple flow control for the API buffer, so that a part of the API buffer can be executed only if a particular condition is satisfied.

The available flow control functions are listed below:

IF ELSE IF ELSE END IF

These flow control functions can be nested up to 100 levels.

## Flow Control Example

The following code will execute motion based on the I/O output state as described below:

If bit 0.0 is on, the first axis will execute motion. Otherwise, if bit 0.1 is on, the second axis will execute motion. Otherwise, the third axis will execute motion. The motion will be in the positive direction if bit 0.2 is on and in the
negative direction if bit 0.2 is off.

```cpp
wmx3Api::Motion::PosCommand pos;
wmx3Api::ApiBufferCondition cond;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 10000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;

//Set the IF branch
cond.bufferConditionType = ApiBufferConditionType::IOOutput;
cond.arg.ioOutput.byteAddress = 0;
cond.arg.ioOutput.bitAddress = 0;
wmxlib_ApiBuffer->FlowIf(&cond);

//Set the nested IF branch
cond.arg.ioOutput.byteAddress = 0;
cond.arg.ioOutput.bitAddress = 2;
wmxlib_ApiBuffer->FlowIf(&cond);

//Add position command
pos.axis = 0;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Set the nested ELSE branch
wmxlib_ApiBuffer->FlowElse();

//Add position command
pos.axis = 0;
pos.target = -10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Set the nested END IF
wmxlib_ApiBuffer->FlowEndIf();

//Set the ELSE IF branch
cond.arg.ioOutput.byteAddress = 0;
cond.arg.ioOutput.bitAddress = 1;
wmxlib_ApiBuffer->FlowElseIf(&cond);

//Set the nested IF branch
cond.arg.ioOutput.byteAddress = 0;
cond.arg.ioOutput.bitAddress = 2;
wmxlib_ApiBuffer->FlowIf(&cond);

//Add position command
pos.axis = 1;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Set the nested ELSE branch
wmxlib_ApiBuffer->FlowElse();

//Add position command
pos.axis = 1;
pos.target = -10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Set the nested END IF
wmxlib_ApiBuffer->FlowEndIf();

//Set the ELSE branch
wmxlib_ApiBuffer->FlowElse();

//Set the nested IF branch
cond.arg.ioOutput.byteAddress = 0;
cond.arg.ioOutput.bitAddress = 2;
wmxlib_ApiBuffer->FlowIf(&cond);

//Add position command
pos.axis = 2;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Set the nested ELSE branch
wmxlib_ApiBuffer->FlowElse();

//Add position command
pos.axis = 2;
pos.target = -10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Set the nested END IF
wmxlib_ApiBuffer->FlowEndIf();

//Set the END IF
wmxlib_ApiBuffer->FlowEndIf();

wmxlib_ApiBuffer->EndRecordBufferChannel();

wmxlib_ApiBuffer->Execute(0);
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
