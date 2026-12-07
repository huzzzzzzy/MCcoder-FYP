# wmx3Api::AdvMotion::SimulatePathIntpl3DCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SimulatePathIntpl3DCommand
- SimulatePathIntpl3DCommand
- AdvMotion_Simulate3DPathIntplCommand
- AdvMotion::SimulatePathIntpl3DCommand
- axis
- profile
- numPoints
- type
- target
- circleIntermediateTarget
- timeMilliseconds
- enableAutoSmooth
- autoSmoothRadius
- enableConstProfile
- setStartPos
- startPos

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_simulate_path_intpl3_d_command.html
- classwmx3_api_1_1_adv_motion_1_1_simulate_path_intpl3_d_command.html

Qualified members:
- wmx3Api::AdvMotion::SimulatePathIntpl3DCommand::numPoints :: unsigned int numPoints
- wmx3Api::AdvMotion::SimulatePathIntpl3DCommand::enableAutoSmooth :: char enableAutoSmooth
- wmx3Api::AdvMotion::SimulatePathIntpl3DCommand::enableConstProfile :: char enableConstProfile
- wmx3Api::AdvMotion::SimulatePathIntpl3DCommand::setStartPos :: char setStartPos

## Overview

This class contains data for simulating a 3D path interpolation motion.

## Data members

Data member: int axis [ constants::max3DPathInterpolateDimensions ]
Description: The axes of the simulation.

Data member: Profile profile [ constants::maxPathInterpolateAppendPoints ]
Description: The profile of the simulation for each segment.

Data member: unsigned int numPoints
Description: The number of segments in the path interpolation.

Data member: PathIntplSegmentType::T type [ constants::maxPathInterpolateAppendPoints ]
Description: The segment types of the segments in the path interpolation.

Data member: double target [ constants::max3DPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: The target positions for each segment.

Data member: double circleIntermediateTarget [ constants::max3DPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: For circular interpolation segments, the intermediate position that the arc travels through. This value only affects circular interpolation segments. This value should be specified in the indices for which type is Circular .

Data member: double timeMilliseconds [ constants::maxPathInterpolateAppendPoints ]
Description: The pause time for pause segments, in units of milliseconds. This value only affects pause segments. This value should be specified in the indices for which type is Pause .

Data member: char enableAutoSmooth
Description: 0: Disable auto smoothing, 1: Enable auto smoothing. If enabled, circular interpolations will automatically be inserted between two consecutive linear interpolations to smooth out the transition and prevent the interpolating
axes from changing the velocity suddenly.

Data member: double autoSmoothRadius [ constants::maxPathInterpolateAppendPoints ]
Description: The distance along the linear interpolation to replace with a circular interpolation if enableAutoSmooth is set to enabled. If either linear interpolation is shorter than this value, this value will be reduced to equal the
shorter of the two linear interpolations.

Data member: char enableConstProfile
Description: If set to 0, a separate profile will be calculated for each interpolation segment. If set to 1, only one profile will be calculated for the entire path (only the first index of the profile array will be used).

Data member: char setStartPos
Description: 0: The start positions of the axes are set to the command positions of the axes at the time the simulation is started; 1: The start positions of the axes are set to the values in startPos.

Data member: double startPos [ constants::max3DPathInterpolateDimensions ]
Description: If setStartPos is 1, the start positions of the axes of the simulated path interpolation command are set to these values.
