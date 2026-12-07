# wmx3Api::HomeState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::HomeState
- HomeState
- Idle
- ZPulseSearch
- ZPulseSearchReverse
- ZPulseSearchPauseReverse
- HSSearch
- HSSearchPause
- HSAndZPulseSearch
- HSAndZPulseSearchPause
- HSOffSearch
- HSOffSearchPause
- HSOffAndZPulseSearch
- HSOffAndZPulseSearchPause
- LSSearch
- LSSearchPause
- HSClearReverse
- HSClearReversePause
- HSFallingEdgeSearchReverse
- HSFallingEdgeSearchReversePause
- LSFallingEdgeSearchReverse
- LSFallingEdgeSearchReversePause
- TouchProbeSearch
- TouchProbeSearchPause
- SecondHSSearch
- SecondHSSearchPause
- SecondTouchProbeSearch
- SecondTouchProbeSearchPause
- MechanicalEndDetection
- HomeShift
- HomeShiftPause
- Cancel

Source pages:
- classwmx3_api_1_1_home_state.html
- classwmx3_api_1_1_home_state.html

Enum values:
- wmx3Api::HomeState::Idle
- wmx3Api::HomeState::ZPulseSearch
- wmx3Api::HomeState::ZPulseSearchReverse
- wmx3Api::HomeState::ZPulseSearchPauseReverse
- wmx3Api::HomeState::HSSearch
- wmx3Api::HomeState::HSSearchPause
- wmx3Api::HomeState::HSAndZPulseSearch
- wmx3Api::HomeState::HSAndZPulseSearchPause
- wmx3Api::HomeState::HSOffSearch
- wmx3Api::HomeState::HSOffSearchPause
- wmx3Api::HomeState::HSOffAndZPulseSearch
- wmx3Api::HomeState::HSOffAndZPulseSearchPause
- wmx3Api::HomeState::LSSearch
- wmx3Api::HomeState::LSSearchPause
- wmx3Api::HomeState::HSClearReverse
- wmx3Api::HomeState::HSClearReversePause
- wmx3Api::HomeState::HSFallingEdgeSearchReverse
- wmx3Api::HomeState::HSFallingEdgeSearchReversePause
- wmx3Api::HomeState::LSFallingEdgeSearchReverse
- wmx3Api::HomeState::LSFallingEdgeSearchReversePause
- wmx3Api::HomeState::TouchProbeSearch
- wmx3Api::HomeState::TouchProbeSearchPause
- wmx3Api::HomeState::SecondHSSearch
- wmx3Api::HomeState::SecondHSSearchPause
- wmx3Api::HomeState::SecondTouchProbeSearch
- wmx3Api::HomeState::SecondTouchProbeSearchPause
- wmx3Api::HomeState::MechanicalEndDetection
- wmx3Api::HomeState::HomeShift
- wmx3Api::HomeState::HomeShiftPause
- wmx3Api::HomeState::Cancel

## Overview

This enumerator class enumerates the homing states of axes executing homing.

## Enumerator documentation

Enumerator: wmx3Api::HomeState::Idle
Description: The axis is not homing.

Enumerator: wmx3Api::HomeState::ZPulseSearch
Description: The axis is searching for the Z-pulse (index pulse).

Enumerator: wmx3Api::HomeState::ZPulseSearchReverse
Description: The axis is searching for the Z-pulse (index pulse) in the reverse direction.

Enumerator: wmx3Api::HomeState::ZPulseSearchPauseReverse
Description: The axis has paused while searching for the Z-pulse (index pulse) in the reverse direction.

Enumerator: wmx3Api::HomeState::HSSearch
Description: The axis is searching for the home switch.

Enumerator: wmx3Api::HomeState::HSSearchPause
Description: The axis has paused while searching for the home switch.

Enumerator: wmx3Api::HomeState::HSAndZPulseSearch
Description: The axis is searching for the home switch and the Z-pulse (index pulse).

Enumerator: wmx3Api::HomeState::HSAndZPulseSearchPause
Description: The axis has paused while searching for the home switch and the Z-pulse (index pulse).

Enumerator: wmx3Api::HomeState::HSOffSearch
Description: The axis is searching for the falling edge of the home switch.

Enumerator: wmx3Api::HomeState::HSOffSearchPause
Description: The axis has paused while searching for the falling edge of the home switch.

Enumerator: wmx3Api::HomeState::HSOffAndZPulseSearch
Description: The axis is searching for the falling edge of the home switch and the Z-pulse (index pulse).

Enumerator: wmx3Api::HomeState::HSOffAndZPulseSearchPause
Description: The axis has paused while searching for the falling edge of the home switch and the Z-pulse (index pulse).

Enumerator: wmx3Api::HomeState::LSSearch
Description: The axis is searching for the limit switch.

Enumerator: wmx3Api::HomeState::LSSearchPause
Description: The axis has paused while searching for the limit switch.

Enumerator: wmx3Api::HomeState::HSClearReverse
Description: The axis is moving in the reverse direction to clear the home switch.

Enumerator: wmx3Api::HomeState::HSClearReversePause
Description: The axis has paused while moving in the reverse direction to clear the home switch.

Enumerator: wmx3Api::HomeState::HSFallingEdgeSearchReverse
Description: The axis is searching for the home switch falling edge in the reverse direction.

Enumerator: wmx3Api::HomeState::HSFallingEdgeSearchReversePause
Description: The axis has paused while searching for the home switch falling edge in the reverse direction.

Enumerator: wmx3Api::HomeState::LSFallingEdgeSearchReverse
Description: The axis is searching for the limit switch falling edge in the reverse direction.

Enumerator: wmx3Api::HomeState::LSFallingEdgeSearchReversePause
Description: The axis has paused while searching for the limit switch falling edge in the reverse direction.

Enumerator: wmx3Api::HomeState::TouchProbeSearch
Description: The axis is searching for the touch probe.

Enumerator: wmx3Api::HomeState::TouchProbeSearchPause
Description: The axis has paused while searching for the touch probe.

Enumerator: wmx3Api::HomeState::SecondHSSearch
Description: The axis is searching for the home switch for the second time.

Enumerator: wmx3Api::HomeState::SecondHSSearchPause
Description: The axis has paused while searching for the home switch for the second time.

Enumerator: wmx3Api::HomeState::SecondTouchProbeSearch
Description: The axis is searching for the touch probe for the second time.

Enumerator: wmx3Api::HomeState::SecondTouchProbeSearchPause
Description: The axis has paused while searching for the touch probe for the second time.

Enumerator: wmx3Api::HomeState::MechanicalEndDetection
Description: The axis is searching for the mechanical end.

Enumerator: wmx3Api::HomeState::HomeShift
Description: The axis is executing home shift motion.

Enumerator: wmx3Api::HomeState::HomeShiftPause
Description: The axis has paused while executing the home shift motion.

Enumerator: wmx3Api::HomeState::Cancel
Description: The axis is canceling homing.
