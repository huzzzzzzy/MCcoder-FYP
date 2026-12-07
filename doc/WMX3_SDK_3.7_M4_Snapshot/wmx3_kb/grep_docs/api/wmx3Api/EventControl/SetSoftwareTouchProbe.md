# wmx3Api::EventControl::SetSoftwareTouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::SetSoftwareTouchProbe
- SetSoftwareTouchProbe
- WMX3APIFUNC SetSoftwareTouchProbe(unsigned int channel, unsigned char enable, int axis, int byteAddrs, int bitOffset, unsigned char logic, TouchProbeMode::T mode);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC SetSoftwareTouchProbe ( unsigned int channel , unsigned char enable , int axis , int byteAddrs , int bitOffset , unsigned char logic , TouchProbeMode::T mode )
```

## Documentation

```cpp
WMX3APIFUNC SetSoftwareTouchProbe ( unsigned int channel , unsigned char enable , int axis , int byteAddrs , int bitOffset , unsigned char logic , TouchProbeMode::T mode )
```

Source: classwmx3_api_1_1_event_control.html#a6e05ee35ddcf3339049f82c17de1ed68

Set parameters for a software touch probe channel. A software touch probe channel is able to latch onto the encoder data of an axis when a particular input signal is detected.

Parameters [in] channel The channel of the software touch probe. The number of available channels is contained in the maxTouchprobeChannel constant. Touch probe parameters are unique to each channel. [in] enable Whether the software touch
probe is enabled or not. The API function EnableSoftwareTouchProbe can be used to enable or disable a software touch probe without modifying the touch probe parameters. [in] axis The axis to latch the encoder data. [in] byteAddrs The byte
address of the input signal that triggers latching the encoder data. [in] bitOffset The bit address of the input signal that triggers latching the encoder data. [in] logic The polarity of the input signal. If set to 0, the encoder data is
latched when the input signal changes from 1 to 0. If set to 1, the encoder data is latched when the input signal changes from 0 to 1. [in] mode The mode of the software touch probe. If set to LatchFirst , the latched encoder data will not
be overwritten when there are subsequent input signal triggers. When the latched data is read using the GetSoftwareTouchProbeCounterValue API function, the software touch probe is considered to have no latched data any more, and the
software touch probe will be able to latch encoder data again. If set to LatchLast , the latched encoder data will be overwritten when there are subsequent input signal triggers.

See also Software Touch Probe
