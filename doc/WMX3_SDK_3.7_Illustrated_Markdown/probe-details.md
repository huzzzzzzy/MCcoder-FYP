# Failed legacy declarations and current signatures

Methods with recorded incompatible legacy declarations. Current declarations below come from the installed SDK headers.

## wmx3Api::AdvMotion::StartCSplinePos

### Legacy declarations that failed

```
WMX3APIFUNC StartCSplinePos ( int channel , PointTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , double * pPointTimeMilliseconds , Trigger * pTrigger )
WMX3APIFUNC StartCSplinePos ( int channel , TotalTimeSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
WMX3APIFUNC StartCSplinePos ( int channel , ProfileSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
WMX3APIFUNC StartCSplinePos ( int channel , VelAccLimitedSplineCommand * pSplineCommand , unsigned int numPoints , SplinePoint * pPoint , Trigger * pTrigger )
```

### Current checked declarations

```
WMX3APIFUNC StartCSplinePos(int channel, PointTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, double *pPointTimeMilliseconds, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:875 (p0064)
WMX3APIFUNC StartCSplinePos(int channel, TotalTimeSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:876 (p0065)
WMX3APIFUNC StartCSplinePos(int channel, ProfileSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:877 (p0066)
WMX3APIFUNC StartCSplinePos(int channel, VelAccLimitedSplineCommand *pSplineCommand, unsigned int numPoints, SplinePoint *pPoint, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:878 (p0067)
```

## wmx3Api::AdvMotion::StartPathIntpl3DPos

### Legacy declarations that failed

```
WMX3APIFUNC StartPathIntpl3DPos ( PathIntpl3DCommand * pPathIntplCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
WMX3APIFUNC StartPathIntpl3DPos ( PathIntpl3DCommand * pPathIntplCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PathIntpl3DAdditionalCommand * pPathIntplAddlCommand = NULL )
```

### Current checked declarations

```
WMX3APIFUNC StartPathIntpl3DPos(PathIntpl3DCommand *pPathIntplCommand, unsigned int numAddlCommands = 0, PathIntpl3DAdditionalCommand *pPathIntplAddlCommand = NULL, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:901 (p0042)
WMX3APIFUNC StartPathIntpl3DPos(PathIntpl3DCommand *pPathIntplCommand, TriggerEvents *pTriggerEvents);  // AdvancedMotionApi.h:903 (p0043)
```

## wmx3Api::AdvMotion::StartPathIntplPos

### Legacy declarations that failed

```
WMX3APIFUNC StartPathIntplPos ( PathIntplCommand * pPathIntplCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PathIntplAdditionalCommand * pPathIntplAddlCommand = NULL )
WMX3APIFUNC StartPathIntplPos ( PathIntplCommand * pPathIntplCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PathIntplAdditionalCommand * pPathIntplAddlCommand = NULL )
```

### Current checked declarations

```
WMX3APIFUNC StartPathIntplPos(PathIntplCommand *pPathIntplCommand, unsigned int numAddlCommands = 0, PathIntplAdditionalCommand *pPathIntplAddlCommand = NULL, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:896 (p0149)
WMX3APIFUNC StartPathIntplPos(PathIntplCommand *pPathIntplCommand, TriggerEvents *pTriggerEvents);  // AdvancedMotionApi.h:898 (p0150)
```

## wmx3Api::AdvMotion::StartPathIntplWithRotation

### Legacy declarations that failed

```
WMX3APIFUNC StartPathIntplWithRotation ( int channel , Trigger * pTrigger )
WMX3APIFUNC StartPathIntplWithRotation ( int channel , double pos )
WMX3APIFUNC StartPathIntplWithRotation ( int channel , double pos , Trigger * pTrigger )
WMX3APIFUNC StartPathIntplWithRotation ( int channel , double pos , TriggerEvents * pTriggerEvents )
WMX3APIFUNC StartPathIntplWithRotation ( int channel , unsigned int point )
WMX3APIFUNC StartPathIntplWithRotation ( int channel , unsigned int point , Trigger * pTrigger )
WMX3APIFUNC StartPathIntplWithRotation ( int channel , unsigned int point , TriggerEvents * pTriggerEvents )
```

### Current checked declarations

```
WMX3APIFUNC StartPathIntplWithRotation(int channel, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:912 (p0132)
WMX3APIFUNC StartPathIntplWithRotation(int channel, const PathIntplWithRotationStartOptions& startOpts, TriggerEvents *pTriggerEvents = NULL);  // AdvancedMotionApi.h:913 (p0133)
```

## wmx3Api::AdvSync::StartECAM

### Legacy declarations that failed

```
WMX3APIFUNC StartECAM ( int channel , ECAMData * pECAMData )
```

### Current checked declarations

```
WMX3APIFUNC StartECAM(int slaveChannel);  // AdvancedMotionApi.h:219 (p0170)
WMX3APIFUNC StartECAM(int channelCount, int slaveChannel[]);  // AdvancedMotionApi.h:220 (p0171)
```

## wmx3Api::Motion::StartLinearIntplPos

### Legacy declarations that failed

```
WMX3APIFUNC StartLinearIntplPos ( LinearIntplCommand * pLinearIntplCommand , Trigger * pTrigger )
```

### Current checked declarations

```
WMX3APIFUNC StartLinearIntplPos(LinearIntplCommand *pLinearIntplCommand, TriggerEvents *pTriggerEvents = NULL);  // CoreMotionApi.h:2725 (p0047)
```

## wmx3Api::Motion::StartMov

### Legacy declarations that failed

```
WMX3APIFUNC StartMov ( TriggerPosCommand * pPosCommand )
WMX3APIFUNC StartMov ( unsigned int numCommands , TriggerPosCommand * pPosCommand )
```

### Current checked declarations

```
WMX3APIFUNC StartMov(PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);  // CoreMotionApi.h:2720 (p0103)
WMX3APIFUNC StartMov(unsigned int numCommands, PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);  // CoreMotionApi.h:2723 (p0104)
```

## wmx3Api::Motion::StartPT

### Legacy declarations that failed

```
WMX3APIFUNC StartPT ( PTCommand * pPTCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PTAdditionalCommand * pPTAddlCommand = NULL )
WMX3APIFUNC StartPT ( PTCommand * pPTCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PTAdditionalCommand * pPTAddlCommand = NULL )
```

### Current checked declarations

```
WMX3APIFUNC StartPT(PTCommand* pPTCommand, unsigned int numAddlCommands = 0, PTAdditionalCommand* pPTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);  // CoreMotionApi.h:2839 (p0220)
WMX3APIFUNC StartPT(PTCommand* pPTCommand, TriggerEvents* pTriggerEvents);  // CoreMotionApi.h:2844 (p0221)
```

## wmx3Api::Motion::StartPVT

### Legacy declarations that failed

```
WMX3APIFUNC StartPVT ( PVTCommand * pPVTCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PVTAdditionalCommand * pPVTAddlCommand = NULL )
WMX3APIFUNC StartPVT ( PVTCommand * pPVTCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PVTAdditionalCommand * pPVTAddlCommand = NULL )
WMX3APIFUNC StartPVT ( PVTIntplCommand * pPVTCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , PVTIntplAdditionalCommand * pPVTAddlCommand = NULL )
WMX3APIFUNC StartPVT ( PVTIntplCommand * pPVTCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , PVTIntplAdditionalCommand * pPVTAddlCommand = NULL )
```

### Current checked declarations

```
WMX3APIFUNC StartPVT(PVTCommand* pPVTCommand, unsigned int numAddlCommands = 0, PVTAdditionalCommand* pPVTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);  // CoreMotionApi.h:2837 (p0142)
WMX3APIFUNC StartPVT(PVTIntplCommand* pPVTCommand, unsigned int numAddlCommands = 0, PVTIntplAdditionalCommand* pPVTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);  // CoreMotionApi.h:2838 (p0143)
WMX3APIFUNC StartPVT(PVTCommand* pPVTCommand, TriggerEvents* pTriggerEvents);  // CoreMotionApi.h:2842 (p0144)
WMX3APIFUNC StartPVT(PVTIntplCommand* pPVTCommand, TriggerEvents* pTriggerEvents);  // CoreMotionApi.h:2843 (p0145)
```

## wmx3Api::Motion::StartPos

### Legacy declarations that failed

```
WMX3APIFUNC StartPos ( TriggerPosCommand * pPosCommand )
WMX3APIFUNC StartPos ( unsigned int numCommands , TriggerPosCommand * pPosCommand )
```

### Current checked declarations

```
WMX3APIFUNC StartPos(PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);  // CoreMotionApi.h:2719 (p0019)
WMX3APIFUNC StartPos(unsigned int numCommands, PosCommand *pPosCommand, TriggerEvents *pTriggerEvents = NULL);  // CoreMotionApi.h:2722 (p0020)
```

## wmx3Api::Motion::StartVT

### Legacy declarations that failed

```
WMX3APIFUNC StartVT ( VTCommand * pVTCommand , Trigger * pTrigger , unsigned int numAddlCommands = 0 , VTAdditionalCommand * pVTAddlCommand = NULL )
WMX3APIFUNC StartVT ( VTCommand * pVTCommand , TriggerEvents * pTriggerEvents , unsigned int numAddlCommands = 0 , VTAdditionalCommand * pVTAddlCommand = NULL )
```

### Current checked declarations

```
WMX3APIFUNC StartVT(VTCommand* pVTCommand, unsigned int numAddlCommands = 0, VTAdditionalCommand* pVTAddlCommand = NULL, TriggerEvents* pTriggerEvents = NULL);  // CoreMotionApi.h:2840 (p0225)
WMX3APIFUNC StartVT(VTCommand* pVTCommand, TriggerEvents* pTriggerEvents);  // CoreMotionApi.h:2845 (p0226)
```
