# wmx3Api::TriggerEventInputFunction

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEventInputFunction
- TriggerEventInputFunction
- IOBit
- NotIOBit
- OrIOBit
- AndIOBit
- XorIOBit
- NandIOBit
- NorIOBit
- XnorIOBit
- MBit
- NotMBit
- OrMBit
- AndMBit
- XorMBit
- NandMBit
- NorMBit
- XnorMBit
- Reg
- NotReg
- OrReg
- AndReg
- XorReg
- NandReg
- NorReg
- XnorReg
- EqualPos
- GreaterPos
- LessPos
- EqualVelocity
- GreaterVelocity
- LessVelocity
- EqualTrq
- GreaterTrq
- LessTrq
- RemainingTime
- RemainingDistance
- SameTimeCompletion
- CompletedTime
- CompletedDistance
- StaggeredTimeCompletion
- StaggeredDistanceCompletion
- DistanceToTarget
- AxisIdle
- GreaterPositionError

Source pages:
- classwmx3_api_1_1_trigger_event_input_function.html
- classwmx3_api_1_1_trigger_event_input_function.html
- classwmx3_api_1_1_trigger_event_input_function.html
- classwmx3_api_1_1_trigger_event_input_function.html

Enum values:
- wmx3Api::TriggerEventInputFunction::IOBit
- wmx3Api::TriggerEventInputFunction::NotIOBit
- wmx3Api::TriggerEventInputFunction::OrIOBit
- wmx3Api::TriggerEventInputFunction::AndIOBit
- wmx3Api::TriggerEventInputFunction::XorIOBit
- wmx3Api::TriggerEventInputFunction::NandIOBit
- wmx3Api::TriggerEventInputFunction::NorIOBit
- wmx3Api::TriggerEventInputFunction::XnorIOBit
- wmx3Api::TriggerEventInputFunction::MBit
- wmx3Api::TriggerEventInputFunction::NotMBit
- wmx3Api::TriggerEventInputFunction::OrMBit
- wmx3Api::TriggerEventInputFunction::AndMBit
- wmx3Api::TriggerEventInputFunction::XorMBit
- wmx3Api::TriggerEventInputFunction::NandMBit
- wmx3Api::TriggerEventInputFunction::NorMBit
- wmx3Api::TriggerEventInputFunction::XnorMBit
- wmx3Api::TriggerEventInputFunction::Reg
- wmx3Api::TriggerEventInputFunction::NotReg
- wmx3Api::TriggerEventInputFunction::OrReg
- wmx3Api::TriggerEventInputFunction::AndReg
- wmx3Api::TriggerEventInputFunction::XorReg
- wmx3Api::TriggerEventInputFunction::NandReg
- wmx3Api::TriggerEventInputFunction::NorReg
- wmx3Api::TriggerEventInputFunction::XnorReg
- wmx3Api::TriggerEventInputFunction::EqualPos
- wmx3Api::TriggerEventInputFunction::GreaterPos
- wmx3Api::TriggerEventInputFunction::LessPos
- wmx3Api::TriggerEventInputFunction::EqualVelocity
- wmx3Api::TriggerEventInputFunction::GreaterVelocity
- wmx3Api::TriggerEventInputFunction::LessVelocity
- wmx3Api::TriggerEventInputFunction::EqualTrq
- wmx3Api::TriggerEventInputFunction::GreaterTrq
- wmx3Api::TriggerEventInputFunction::LessTrq
- wmx3Api::TriggerEventInputFunction::RemainingTime
- wmx3Api::TriggerEventInputFunction::RemainingDistance
- wmx3Api::TriggerEventInputFunction::SameTimeCompletion
- wmx3Api::TriggerEventInputFunction::CompletedTime
- wmx3Api::TriggerEventInputFunction::CompletedDistance
- wmx3Api::TriggerEventInputFunction::StaggeredTimeCompletion
- wmx3Api::TriggerEventInputFunction::StaggeredDistanceCompletion
- wmx3Api::TriggerEventInputFunction::DistanceToTarget
- wmx3Api::TriggerEventInputFunction::AxisIdle
- wmx3Api::TriggerEventInputFunction::GreaterPositionError

## Overview

This enumerator class enumerates the input functions (conditions) of trigger events. Also see Input Functions .

## Enumerator documentation

Part: 1/3

Enumerator: wmx3Api::TriggerEventInputFunction::IOBit
Description: The condition is TRUE when the specified I/O input or output bit is 1, and FALSE otherwise. This input function uses the parameters in the IOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NotIOBit
Description: The condition is TRUE when the specified I/O input or output bit is 0, and FALSE otherwise. This input function uses the parameters in the NotIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::OrIOBit
Description: The condition is TRUE when either of the two specified I/O input or output bits is 1, and FALSE otherwise. This input function uses the parameters in the OrIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::AndIOBit
Description: The condition is TRUE when both of the two specified I/O input or output bits are 1, and FALSE otherwise. This input function uses the parameters in the AndIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::XorIOBit
Description: The condition is TRUE when only one of the two specified I/O input or output bits is 1, and FALSE otherwise. This input function uses the parameters in the XorIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NandIOBit
Description: The condition is FALSE when both of the two specified I/O input or output bits are 1, and TRUE otherwise. This input function uses the parameters in the NandIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NorIOBit
Description: The condition is FALSE when either of the two specified I/O input or output bits is 1, and TRUE otherwise. This input function uses the parameters in the NorIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::XnorIOBit
Description: The condition is FALSE when only one of the two specified I/O input or output bits is 1, and TRUE otherwise. This input function uses the parameters in the XnorIOBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::MBit
Description: The condition is TRUE when the specified user memory bit is 1, and FALSE otherwise. This input function uses the parameters in the MBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NotMBit
Description: The condition is TRUE when the specified user memory bit is 0, and FALSE otherwise. This input function uses the parameters in the NotMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::OrMBit
Description: The condition is TRUE when either of the two specified user memory bits is 1, and FALSE otherwise. This input function uses the parameters in the OrMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::AndMBit
Description: The condition is TRUE when both of the two specified user memory bits is 1, and FALSE otherwise. This input function uses the parameters in the AndMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::XorMBit
Description: The condition is TRUE when only one of the two specified user memory bits is 1, and FALSE otherwise. This input function uses the parameters in the XorMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NandMBit
Description: The condition is FALSE when both of the two specified user memory bits is 1, and TRUE otherwise. This input function uses the parameters in the NandMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NorMBit
Description: The condition is FALSE when either of the two specified user memory bits is 1, and TRUE otherwise. This input function uses the parameters in the NorMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::XnorMBit
Description: The condition is FALSE when only one of the two specified user memory bits is 1, and TRUE otherwise. This input function uses the parameters in the XnorMBit structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::Reg
Description: The condition is TRUE when the specified register is 1, and FALSE otherwise. This input function uses the parameters in the Reg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NotReg
Description: The condition is TRUE when the specified register is 0, and FALSE otherwise. This input function uses the parameters in the NotReg structure of TriggerEvent .

Part: 2/3

Enumerator: wmx3Api::TriggerEventInputFunction::OrReg
Description: The condition is TRUE when either of the two specified registers is 1, and FALSE otherwise. This input function uses the parameters in the OrReg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::AndReg
Description: The condition is TRUE when both of the two specified registers is 1, and FALSE otherwise. This input function uses the parameters in the AndReg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::XorReg
Description: The condition is TRUE when only one of the two specified registers is 1, and FALSE otherwise. This input function uses the parameters in the XorReg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NandReg
Description: The condition is FALSE when both of the two specified registers is 1, and TRUE otherwise. This input function uses the parameters in the NandReg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::NorReg
Description: The condition is FALSE when either of the two specified registers is 1, and TRUE otherwise. This input function uses the parameters in the NorReg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::XnorReg
Description: The condition is FALSE when only one of the two specified registers is 1, and TRUE otherwise. This input function uses the parameters in the XnorReg structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::EqualPos
Description: The condition is TRUE when the position of the specified axis equals the specified value, and FALSE otherwise. This input function uses the parameters in the EqualPos structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::GreaterPos
Description: The condition is TRUE when the position of the specified axis is greater than the specified value, and FALSE otherwise. This input function uses the parameters in the GreaterPos structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::LessPos
Description: The condition is TRUE when the position of the specified axis is less than the specified value, and FALSE otherwise. This input function uses the parameters in the LessPos structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::EqualVelocity
Description: The condition is TRUE when the velocity of the specified axis equals the specified value, and FALSE otherwise. This input function uses the parameters in the EqualVelocity structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::GreaterVelocity
Description: The condition is TRUE when the velocity of the specified axis is greater than the specified value, and FALSE otherwise. This input function uses the parameters in the GreaterVelocity structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::LessVelocity
Description: The condition is TRUE when the velocity of the specified axis is less than the specified value, and FALSE otherwise. This input function uses the parameters in the LessVelocity structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::EqualTrq
Description: The condition is TRUE when the torque of the specified axis equals the specified value, and FALSE otherwise. This input function uses the parameters in the EqualTrq structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::GreaterTrq
Description: The condition is TRUE when the torque of the specified axis is greater than the specified value, and FALSE otherwise. This input function uses the parameters in the GreaterTrq structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::LessTrq
Description: The condition is TRUE when the torque of the specified axis is less than the specified value, and FALSE otherwise. This input function uses the parameters in the LessTrq structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::RemainingTime
Description: The condition is TRUE under the same conditions as the RemainingTime trigger type. This input function uses the parameters in the RemainingTime structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::RemainingDistance
Description: The condition is TRUE under the same conditions as the RemainingDistance trigger type. This input function uses the parameters in the RemainingDistance structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::SameTimeCompletion
Description: The condition is TRUE under the same conditions as the SameTimeCompletion trigger type. This input function uses the parameters in the SameTimeCompletion structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::CompletedTime
Description: The condition is TRUE under the same conditions as the CompletedTime trigger type. This input function uses the parameters in the CompletedTime structure of TriggerEvent .

Part: 3/3

Enumerator: wmx3Api::TriggerEventInputFunction::CompletedDistance
Description: The condition is TRUE under the same conditions as the CompletedDistance trigger type. This input function uses the parameters in the CompletedDistance structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::StaggeredTimeCompletion
Description: The condition is TRUE under the same conditions as the StaggeredTimeCompletion trigger type. This input function uses the parameters in the StaggeredTimeCompletion structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::StaggeredDistanceCompletion
Description: The condition is TRUE under the same conditions as the StaggeredDistanceCompletion trigger type. There is a limitation that the StaggeredDistanceCompletion condition can be defined only once in each TriggerEvents object. This
input function uses the parameters in the StaggeredDistanceCompletion structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::DistanceToTarget
Description: The condition is TRUE under the same conditions as the DistanceToTarget trigger type. This input function uses the parameters in the DistanceToTarget structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::AxisIdle
Description: The condition is TRUE under the same conditions as the AxisIdle trigger type. This input function uses the parameters in the AxisIdle structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventInputFunction::GreaterPositionError
Description: The condition is TRUE when the position error of the specified axis is greater than the specified value, and FALSE otherwise. This input function uses the parameters in the GreaterPositionError structure of TriggerEvent .
