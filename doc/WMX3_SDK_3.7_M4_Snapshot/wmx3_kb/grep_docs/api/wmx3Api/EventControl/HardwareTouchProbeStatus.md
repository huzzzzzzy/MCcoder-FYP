# wmx3Api::EventControl::HardwareTouchProbeStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::HardwareTouchProbeStatus
- HardwareTouchProbeStatus
- EventControl_HardwareTouchProbeStatus
- EventControl::HardwareTouchProbeStatus
- axis
- enabled
- mode
- triggerSource
- channel
- latched
- latchedValueCount
- latchedValue
- latchedPos

Source pages:
- classwmx3_api_1_1_event_control_1_1_hardware_touch_probe_status.html
- classwmx3_api_1_1_event_control_1_1_hardware_touch_probe_status.html

Qualified members:
- wmx3Api::EventControl::HardwareTouchProbeStatus::axis :: int axis
- wmx3Api::EventControl::HardwareTouchProbeStatus::enabled :: unsigned char enabled
- wmx3Api::EventControl::HardwareTouchProbeStatus::mode :: TouchProbeMode::T mode
- wmx3Api::EventControl::HardwareTouchProbeStatus::triggerSource :: TouchProbeSource::T triggerSource
- wmx3Api::EventControl::HardwareTouchProbeStatus::channel :: unsigned int channel
- wmx3Api::EventControl::HardwareTouchProbeStatus::latched :: unsigned char latched
- wmx3Api::EventControl::HardwareTouchProbeStatus::latchedValueCount :: unsigned int latchedValueCount

## Overview

This class contains the status of a hardware touch probe channel.

## Data members

Data member: int axis
Description: The axis of the hardware touch probe.

Data member: unsigned char enabled
Description: This value will equal 0 if the hardware touch probe is disabled and 1 if the hardware touch probe is enabled.

Data member: TouchProbeMode::T mode
Description: The mode of the touch probe.

Data member: TouchProbeSource::T triggerSource
Description: The trigger source of the touch probe.

Data member: unsigned int channel
Description: The channel of the touch probe. This can be 0 or 1.

Data member: unsigned char latched
Description: A pointer to an unsigned char that will contain whether the hardware touch probe channel has latched data. This value is set to 1 if encoder data has been latched. This value is reset to 0 whenever the SetHardwareTouchProbe
function or the EnableHardwareTouchProbe function is called.

Data member: unsigned int latchedValueCount
Description: The number of latched encoder data in the latchedValue array. This value is reset to 0 whenever the SetHardwareTouchProbe function is called, but not when the EnableHardwareTouchProbe function is called.

Data member: unsigned int latchedValue [ constants::maxHardwareTouchProbeLatchedValues ]
Description: A buffer array that contains the latched encoder data. The first numLatchedValue elements of the array contain the latched encoder data, with the newer latched encoder data occupying the higher element index. The latched
encoder data is a raw 32-bit integer encoder value, and is not in the same coordinates as the axis position (which is affected by factors such as the home position, gear ratio, and compensation). This array is cleared whenever the
SetHardwareTouchProbe function is called, but not when the EnableHardwareTouchProbe function is called.

Data member: double latchedPos [ constants::maxHardwareTouchProbeLatchedValues ]
Description: A buffer array that contains the same data as the latchedValue array, but in the same coordinates as the axis position (and thus is affected by factors such as home position, gear ratio, and compensation). Because this value is
in the axis position coordinates, any multi-turn data (when the encoder loops around the 32-bit integer range) will be reflected in the latched position.
