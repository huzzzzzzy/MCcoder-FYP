# wmx3Api::EventControl::GetSoftwareTouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::GetSoftwareTouchProbe
- GetSoftwareTouchProbe
- WMX3APIFUNC GetSoftwareTouchProbe(unsigned int channel, unsigned char *pEnabled, int *pAxis, int *pByteAddrs, int *pBitOffset, unsigned char *pLogic, TouchProbeMode::T *pMode);
- wmx3Api::EventControl
- EventControl

## Signatures

```cpp
WMX3APIFUNC GetSoftwareTouchProbe ( unsigned int channel , unsigned char * pEnabled , int * pAxis , int * pByteAddrs , int * pBitOffset , unsigned char * pLogic , TouchProbeMode::T * pMode )
```

## Documentation

```cpp
WMX3APIFUNC GetSoftwareTouchProbe ( unsigned int channel , unsigned char * pEnabled , int * pAxis , int * pByteAddrs , int * pBitOffset , unsigned char * pLogic , TouchProbeMode::T * pMode )
```

Source: classwmx3_api_1_1_event_control.html#a6a6f93c7fa2730e4902012f3112e2427

Get parameters of a software touch probe channel.

Parameters [in] channel The channel of the software touch probe. The number of available channels is contained in the maxTouchprobeChannel constant. Touch probe parameters are unique to each channel. [out] pEnabled A pointer to an unsigned
char that will contain whether the software touch probe is enabled or not. The API function EnableSoftwareTouchProbe can be used to enable or disable a software touch probe without modifying the touch probe parameters. [out] pAxis A pointer
to an int that will contain the axis to latch the encoder data. [out] pByteAddrs A pointer to an int that will contain the byte address of the input signal that triggers latching the encoder data. [out] pBitOffset A pointer to an int that
will contain the bit address of the input signal that triggers latching the encoder data. [out] pLogic A pointer to an unsigned char that will contain the polarity of the input signal. If set to 0, the encoder data is latched when the input
signal changes from 1 to 0. If set to 1, the encoder data is latched when the input signal changes from 0 to 1. [out] pMode A pointer to a TouchProbeMode variable that will contain the mode of the software touch probe. If set to LatchFirst
, any latched encoder data will not be overwritten when there are subsequent input signal triggers. When the latched data is read using the GetSoftwareTouchProbeCounterValue API function, the software touch probe is considered to have no
latched data any more, and the software touch probe will be able to latch encoder data again. If set to LatchLast , latched encoder data will be overwritten when there are subsequent input signal triggers.
