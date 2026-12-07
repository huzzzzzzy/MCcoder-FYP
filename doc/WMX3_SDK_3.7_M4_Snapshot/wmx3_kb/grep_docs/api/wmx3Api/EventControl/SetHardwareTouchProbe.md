# wmx3Api::EventControl::SetHardwareTouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetHardwareTouchProbe
- SetHardwareTouchProbe
- WMX3APIFUNC SetHardwareTouchProbe(int axis, unsigned char enable, TouchProbeMode::T mode, TouchProbeSource::T triggerSource, unsigned int channel);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetHardwareTouchProbe ( int axis , unsigned char enable , TouchProbeMode::T mode , TouchProbeSource::T triggerSource , unsigned int channel )
```

## Documentation

```cpp
WMX3APIFUNC SetHardwareTouchProbe ( int axis , unsigned char enable , TouchProbeMode::T mode , TouchProbeSource::T triggerSource , unsigned int channel )
```

Source: classwmx3_api_1_1_event_control.html#a1565a61b5210e770015cfd22459745b2

Set parameters for the hardware touch probe of an axis. A hardware touch probe latches the encoder data of the axis when the touch probe input signal is detected.

Parameters [in] axis The axis of the hardware touch probe. [in] enable This value determines the initial state of the hardware touch probe. Set to 0 to disable the hardware touch probe and 1 to enable the hardware touch probe. [in] mode The
mode of the touch probe. If set to LatchFirst , the hardware touch probe will latch the encoder data when the next touch probe input signal is detected, but will not latch the encoder data for any subsequent touch probe input signals. If
set to LatchLast , the hardware touch probe will latch the encoder data each time the touch probe input signal is detected. [in] triggerSource The trigger source of the touch probe. If set to ZPulse , the Z-pulse (index pulse) signal will
trigger the touch probe. If set to TouchProbe , the touch probe signal will trigger the touch probe. The touch probe signal specifications will be dependent on the servo drive, and can often be configured to one of several inputs. [in]
channel The channel of the touch probe. The allowed values are 0 or 1.

See also Hardware Touch Probe
