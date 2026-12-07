# Rewinding the API Buffer

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Advanced Operation > Rewinding the API Buffer
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__a_d_v_a_n_c_e_d__s_e_c3.html

## Rewinding the API Buffer

After an API function in the API buffer has been executed, the buffer memory occupied by that function can be overwritten by other functions that are subsequently added to the buffer. If no functions have been added to the buffer after
calling Execute , then all executed API functions will remain in the buffer memory and the same functions can be executed again with the Rewind function.

## Rewind Example

The following code will rewind the API buffer after executing, and then execute the buffer again.

```cpp
wmx3Api::ApiBufferStatus st;
wmx3Api::Motion::PosCommand pos;
int counter;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//Add a position command to the API buffer
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 10000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Add a position command to the API buffer
pos.axis = 1;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Pause execution until both axes have finished motion
wmxlib_ApiBuffer->Wait(0);
wmxlib_ApiBuffer->Wait(1);

wmxlib_ApiBuffer->EndRecordBufferChannel();

wmxlib_ApiBuffer->Execute(0);

//Check the status periodically to see if execution has finished
counter = 1000;
do {
    wmxlib_ApiBuffer->GetStatus(0, &st);
    Sleep(10);
    counter--; //Counter to prevent infinite loop
} while (st.remainingBlockCount > 0 && counter > 0);

//Rewind the buffer, and then execute it again
wmxlib_ApiBuffer->Rewind(0);
```

Another way of rewinding the API buffer is to enable the autoRewind option when calling the Execute function. If this option is enabled, after executing all API functions in the buffer, the API buffer will rewind back to the first API that
is in the buffer as if the Rewind function is called. The API buffer will be executed repeatedly until stopped.

The following code will set the API buffer to repeatedly execute motion commands until stopped.

```cpp
wmx3Api::Motion::PosCommand pos;
wmx3Api::ApiBufferOptions opt;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//Add a position command to the API buffer
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 40000;
pos.profile.acc = 100000;
pos.profile.dec = 100000;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Pause execution until the axis has finished motion
wmxlib_ApiBuffer->Wait(0);

//Add a position command to the API buffer
pos.target = -10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Pause execution until the axis has finished motion
wmxlib_ApiBuffer->Wait(0);

wmxlib_ApiBuffer->EndRecordBufferChannel();

//Set the API buffer execution options
opt.autoRewind = 1;

wmxlib_ApiBuffer->Execute(0, &opt);
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
