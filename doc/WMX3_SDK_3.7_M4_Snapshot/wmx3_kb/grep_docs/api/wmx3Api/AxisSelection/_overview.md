# wmx3Api::AxisSelection

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::AxisSelection
- AxisSelection
- axisCount
- axis

Source pages:
- classwmx3_api_1_1_axis_selection.html
- classwmx3_api_1_1_axis_selection.html

Qualified members:
- wmx3Api::AxisSelection::axisCount :: int axisCount

## Overview

This class describes a selection of axes.

## Data members

Data member: int axisCount
Description: The number of axes in the selection.

Data member: int axis [ constants::maxAxes ]
Description: An array containing the axis numbers of the selected axes. The first axisCount indices will contain the axis numbers of the selected axes. Entries in all other indices are ignored.
