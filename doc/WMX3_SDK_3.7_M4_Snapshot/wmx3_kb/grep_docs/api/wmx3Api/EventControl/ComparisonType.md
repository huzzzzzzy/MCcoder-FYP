# wmx3Api::EventControl::ComparisonType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::ComparisonType
- ComparisonType
- EventControl_ComparisonType
- EventControl::ComparisonType
- Disable
- Equal
- PositiveDirection
- NegativeDirection
- MoreThan
- LessThan

Source pages:
- classwmx3_api_1_1_event_control_1_1_comparison_type.html
- classwmx3_api_1_1_event_control_1_1_comparison_type.html

Enum values:
- wmx3Api::EventControl::ComparisonType::Disable
- wmx3Api::EventControl::ComparisonType::Equal
- wmx3Api::EventControl::ComparisonType::PositiveDirection
- wmx3Api::EventControl::ComparisonType::NegativeDirection
- wmx3Api::EventControl::ComparisonType::MoreThan
- wmx3Api::EventControl::ComparisonType::LessThan

## Overview

This enumerator class enumerates types of comparisons. Comparisons are used to define conditions for certain functions.

## Enumerator documentation

Enumerator: wmx3Api::EventControl::ComparisonType::Disable
Description: The comparison always yields false.

Enumerator: wmx3Api::EventControl::ComparisonType::Equal
Description: The comparison yields true when the source moves past one of the data points. The source is considered to move past a data point if the source is greater than or equal to the data point this cycle and less than that data point
in the previous cycle, or if the source is less than or equal to the data point this cycle and greater than that data point in the previous cycle.

Enumerator: wmx3Api::EventControl::ComparisonType::PositiveDirection
Description: This comparison yields true when the source moves past one of the data points while moving in the positive direction. This occurs if the source is greater than or equal to a data point this cycle and less than that data point
in the previous cycle.

Enumerator: wmx3Api::EventControl::ComparisonType::NegativeDirection
Description: This comparison yields true when the source moves past one of the data points while moving in the negative direction. This occurs if the source is less than or equal to a data point this cycle and greater than that data point
in the previous cycle.

Enumerator: wmx3Api::EventControl::ComparisonType::MoreThan
Description: The comparison yields true when the source is greater than or equal to one of the data points.

Enumerator: wmx3Api::EventControl::ComparisonType::LessThan
Description: The comparison yields true when the source is less than or equal to one of the data points.
