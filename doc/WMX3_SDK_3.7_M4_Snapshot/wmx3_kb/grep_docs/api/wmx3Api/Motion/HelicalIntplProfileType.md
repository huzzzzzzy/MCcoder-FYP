# wmx3Api::Motion::HelicalIntplProfileType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::HelicalIntplProfileType
- HelicalIntplProfileType
- Motion_HelicalIntplProfileType
- Motion::HelicalIntplProfileType
- Helical
- Circular
- Linear

Source pages:
- classwmx3_api_1_1_motion_1_1_helical_intpl_profile_type.html
- classwmx3_api_1_1_motion_1_1_helical_intpl_profile_type.html

Enum values:
- wmx3Api::Motion::HelicalIntplProfileType::Helical
- wmx3Api::Motion::HelicalIntplProfileType::Circular
- wmx3Api::Motion::HelicalIntplProfileType::Linear

## Overview

This enumerator class enumerates the types of ways to specify the profile for a helical interpolation.

## Enumerator documentation

Enumerator: wmx3Api::Motion::HelicalIntplProfileType::Helical
Description: The profile is specified for the three-dimensional helical path. The three-dimensional motion along the helix will follow the specified profile shape and profile parameters (velocity, acceleration, etc).

Enumerator: wmx3Api::Motion::HelicalIntplProfileType::Circular
Description: The profile is specified for the two-dimensional circular path. The axes executing the circular motion will follow the specified profile shape and profile parameters (velocity, acceleration, etc.), and the axis executing the
linear motion will follow the circular motion.

Enumerator: wmx3Api::Motion::HelicalIntplProfileType::Linear
Description: The profile is specified for the one-dimensional linear path. The axis executing the linear motion (the "Z Axis") will follow the specified profile shape and profile parameters (velocity, acceleration, etc.) and the axes
executing the circular motion will follow the linear motion.
