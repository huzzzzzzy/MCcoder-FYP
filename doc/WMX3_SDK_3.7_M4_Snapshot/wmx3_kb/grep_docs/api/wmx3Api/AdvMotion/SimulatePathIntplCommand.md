# wmx3Api::AdvMotion::SimulatePathIntplCommand

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::SimulatePathIntplCommand
- SimulatePathIntplCommand
- AdvMotion_SimulatePathIntplCommand
- AdvMotion::SimulatePathIntplCommand
- axis
- profile
- numPoints
- type
- direction
- target
- centerPos
- timeMilliseconds
- enableAutoSmooth
- autoSmoothRadius
- enableConstProfile
- setStartPos
- startPos

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_simulate_path_intpl_command.html
- classwmx3_api_1_1_adv_motion_1_1_simulate_path_intpl_command.html

Qualified members:
- wmx3Api::AdvMotion::SimulatePathIntplCommand::numPoints :: unsigned int numPoints
- wmx3Api::AdvMotion::SimulatePathIntplCommand::enableAutoSmooth :: char enableAutoSmooth
- wmx3Api::AdvMotion::SimulatePathIntplCommand::enableConstProfile :: char enableConstProfile
- wmx3Api::AdvMotion::SimulatePathIntplCommand::setStartPos :: char setStartPos

## Overview

This class contains data for simulating a path interpolation motion command.

## Data members

Data member: int axis [ constants::maxPathInterpolateDimensions ]
Description: The axes of the simulation.

Data member: Profile profile [ constants::maxPathInterpolateAppendPoints ]
Description: The profile of the simulation for each segment.

Data member: unsigned int numPoints
Description: The number of segments in the path interpolation.

Data member: PathIntplSegmentType::T type [ constants::maxPathInterpolateAppendPoints ]
Description: The segment types of the segments in the path interpolation.

Data member: char direction [ constants::maxPathInterpolateAppendPoints ]
Description: For circular interpolation segments, 1 for counterclockwise and -1 for clockwise motion. This value only affects circular interpolation segments. This value should be specified in the indices for which type is Circular .

Data member: double target [ constants::maxPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: The target positions for each segment.

Data member: double centerPos [ constants::maxPathInterpolateDimensions ][ constants::maxPathInterpolateAppendPoints ]
Description: The center positions for circular interpolation segments.

Data member: double timeMilliseconds [ constants::maxPathInterpolateAppendPoints ]
Description: The pause time for pause segments, in units of milliseconds. This value only affects pause segments. This value should be specified in the indices for which type is Pause .

Data member: char enableAutoSmooth
Description: 0: Disable auto smoothing, 1: Enable auto smoothing. If enabled, circular interpolations will automatically be inserted between two consecutive linear interpolations to smooth out the transition and prevent either axis from
changing the velocity suddenly.

Data member: double autoSmoothRadius [ constants::maxPathInterpolateAppendPoints ]
Description: The distance along the linear interpolation to replace with a circular interpolation if enableAutoSmooth is set to enabled. If either linear interpolation is shorter than this value, this value will be reduced to equal the
shorter of the two linear interpolations.

Data member: char enableConstProfile
Description: If set to 0, a separate profile will be calculated for each interpolation segment. If set to 1, only one profile will be calculated for the entire path (only the first index of the profile array will be used).

Data member: char setStartPos
Description: 0: The start positions of the axes are set to the command positions of the axes at the time the simulation is started; 1: The start positions of the axes are set to the values in startPos.

Data member: double startPos [ constants::maxPathInterpolateDimensions ]
Description: If setStartPos is 1, the start positions of the axes of the simulated path interpolation command are set to these values.
