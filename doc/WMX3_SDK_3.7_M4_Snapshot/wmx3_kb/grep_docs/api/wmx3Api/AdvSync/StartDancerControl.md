# wmx3Api::AdvSync::StartDancerControl

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::StartDancerControl
- StartDancerControl
- WMX3APIFUNC StartDancerControl(int axis, DancerControlOptions *pDancerControlOptions);
- wmx3Api::AdvSync

## Signatures

```cpp
WMX3APIFUNC StartDancerControl ( int axis , DancerControlOptions * pDancerControlOptions )
```

## Documentation

```cpp
WMX3APIFUNC StartDancerControl ( int axis , DancerControlOptions * pDancerControlOptions )
```

Source: classwmx3_api_1_1_adv_sync.html#adb219255def3a40099b5bf9eaf8082e9

Start dancer control.

Parameters [in] axis The axis to execute dancer control. [in] pDancerControlOptions A pointer to a DancerControlOptions object that contains the options for dancer control.

Remarks

Dancer control is a function to control a velocity mode axis using a PID loop with the input taken from a segment of the I/O. The velocity command of the axis is set according to the following equation:

Velocity Command = P(t) * P_Gain + I(t) * I_Gain + D(t) * D_Gain

P(t) = (input - input_zero) / (input_max - input_min)

I(t) = sum of P(T) from T = t-n to T = t

D(t) = (1/m) * sum of P(T) - P(T-1) from T = t to T = t-m

= (1/m) * (P(t) - P(t-m))

P_Gain, I_Gain, and D_Gain are specified by the dancer control option settings. These should be adjusted to tune the dancer control to achieve the desired response for the machine.

input is the current input, taken from a segment of the I/O. The address and size of the I/O segment are specified by the dancer control option settings.

input_zero is the input at which P(t) equals zero. This is the input that the dancer control should settle to.

input_min and input_max specify the expected range of inputs. If set correctly, the range of P(t) will have a span of 1. Depending on the value of input_zero, the range may be from 0 to 1, from -1 to 0, from -0.5 to 0.5, etc. If the input
falls below input_min or exceeds input_max, P(t) will exceed this range.

m is the derivative sample size specified by the dancer control settings. If set to 0, the derivative sample size will be 1.

n is the number of time cycles to take the integral over, as specified by the dancer control settings. If set to 0, the integral will be taken over the entire time that the dancer control is in operation, after starting dancer control.

If the above options are configured correctly, the dancer control will settle to the state where the input is equal to input_zero, with the desired response characteristics.

Dancer control may only be executed while the axis is in Velocity mode.

Dancer control may only be executed while the axis is in Idle or DancerControl operation state.
