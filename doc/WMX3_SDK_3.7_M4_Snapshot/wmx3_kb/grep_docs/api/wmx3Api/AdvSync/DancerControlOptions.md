# wmx3Api::AdvSync::DancerControlOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::DancerControlOptions
- DancerControlOptions
- AdvSync_DancerControlOptions
- AdvSync::DancerControlOptions
- proportionalGain
- integralGain
- derivativeGain
- gainFactor
- derivativeSamples
- integralTimeCycles
- maxIntegral
- inputByteAddress
- inputSize
- inputZero
- inputMax
- inputMin
- useOutput
- zeroClampMinInput
- zeroClampMinVel

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_dancer_control_options.html
- classwmx3_api_1_1_adv_sync_1_1_dancer_control_options.html

Qualified members:
- wmx3Api::AdvSync::DancerControlOptions::proportionalGain :: double proportionalGain
- wmx3Api::AdvSync::DancerControlOptions::integralGain :: double integralGain
- wmx3Api::AdvSync::DancerControlOptions::derivativeGain :: double derivativeGain
- wmx3Api::AdvSync::DancerControlOptions::gainFactor :: double gainFactor
- wmx3Api::AdvSync::DancerControlOptions::derivativeSamples :: int derivativeSamples
- wmx3Api::AdvSync::DancerControlOptions::integralTimeCycles :: int integralTimeCycles
- wmx3Api::AdvSync::DancerControlOptions::maxIntegral :: double maxIntegral
- wmx3Api::AdvSync::DancerControlOptions::inputByteAddress :: unsigned int inputByteAddress
- wmx3Api::AdvSync::DancerControlOptions::inputSize :: unsigned int inputSize
- wmx3Api::AdvSync::DancerControlOptions::inputZero :: double inputZero
- wmx3Api::AdvSync::DancerControlOptions::inputMax :: double inputMax
- wmx3Api::AdvSync::DancerControlOptions::inputMin :: double inputMin
- wmx3Api::AdvSync::DancerControlOptions::useOutput :: unsigned char useOutput
- wmx3Api::AdvSync::DancerControlOptions::zeroClampMinInput :: double zeroClampMinInput
- wmx3Api::AdvSync::DancerControlOptions::zeroClampMinVel :: double zeroClampMinVel

## Overview

This class contains options for dancer control.

## Data members

Data member: double proportionalGain
Description: The proportional gain to multiply P(t) by.

Data member: double integralGain
Description: The integral gain to multiply I(t) by.

Data member: double derivativeGain
Description: The derivative gain to multiply D(t) by.

Data member: double gainFactor
Description: A gain factor to multiply P(t), I(t), and D(t) by. This has the same effect as multiplying proportionalGain, integralGain, and derivativeGain by this factor. This parameter may be convenient when all gains should be increased
or decreased by the same factor.

Data member: int derivativeSamples
Description: The number of derivative samples to take. When calculating D(t), the derivative over the past derivativeSamples cycles is averaged. The maximum allowed value is 8. If set to 0, derivativeSamples is considered to be 1.

Data member: int integralTimeCycles
Description: The number of cycles to calculate the integral over. When calculating I(t), the integral over the past integralTimeCycles cycles is taken. The maximum allowed value is 1024. If set to 0, integralTimeCycles is considered to be
infinity, and the integral will be taken from the time that dancer control was started to the current time.

Data member: double maxIntegral
Description: The maximum absolute value for I(t). If this is set to a positive value, if the absolute value of I(t) would exceed this value, the measured integral for that cycle is reduced so that the absolute value of I(t) would equal this
value. If this is set to zero or a negative value, there is no maximum value for I(t).

Data member: unsigned int inputByteAddress
Description: The byte address of the I/O segment to use as the input.

Data member: unsigned int inputSize
Description: The byte size of the I/O segment to use as the input.

Data member: double inputZero
Description: The value of the input at which P(t) should equal zero. When the gains are configured appropriately, the PID loop will settle to this input value.

Data member: double inputMax
Description: The expected maximum value of the input. P(t) at inputMax minus P(t) at inputMin will equal 1.

Data member: double inputMin
Description: The expected minimum value of the input. P(t) at inputMax minus P(t) at inputMin will equal 1.

Data member: unsigned char useOutput
Description: If set to 0, the I/O segment is read from the I/O input space. If set to 1, the I/O segment is read from the I/O output space.

Data member: double zeroClampMinInput
Description: The minimum value of the input below which the velocity command will be forcefully set to 0. Both the zeroClampMinInput and zeroClampMinVel must be satisfied for the velocity command to be clamped to zero.

Data member: double zeroClampMinVel
Description: The minimum value of the calculated velocity command from the PID loop below which the velocity command will be forcefully set to 0. Both the zeroClampMinInput and zeroClampMinVel must be satisfied for the velocity command to
be clamped to zero.
