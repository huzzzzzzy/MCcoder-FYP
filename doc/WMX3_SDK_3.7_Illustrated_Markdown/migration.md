# WMX3 3.6u1 to SDK 3.7 compatibility

These differences were identified by comparing the 3.6u1 manual with the SDK 3.7 headers and compile probes used by the MCCoder project.

| Area | 3.6u1 manual or old call form | SDK 3.7 project form |
| --- | --- | --- |
| I/O type names | `Io`, `IoLogInput`, `IoEventInput`, `IoEventOutput` | `IO`, `IOLogInput`, `IOEventInput`, `IOEventOutput`. [I/O guide](guide/sdk37-compat/io.md) |
| Triggered motion | Some `Trigger*` overloads and `Motion::TriggerPosCommand`. | Use the declared `TriggerEvents*` overload. For position commands, configure `Motion::PosCommand` with trigger events. [Trigger guide](guide/sdk37-compat/trigger.md) |
| Interpolation arguments | Old extended overload forms for PVT, PT, VT and selected path methods. | The extended forms put `TriggerEvents*` after additional command parameters. Check each method for a short overload. [StartPVT signatures](api/wmx3Api/Motion/StartPVT.md) |
| Rotating path start | Older scalar overloads for a start position or point number. | Pass `const AdvMotion::PathIntplWithRotationStartOptions&`. [StartPathIntplWithRotation signatures](api/wmx3Api/AdvMotion/StartPathIntplWithRotation.md) |
| E-CAM usage | Use the 3.6u1 material as historical context. | The project uses `ECAMMasterData` and `ECAMSlaveData` with separate master and slave configuration calls. [E-CAM guide](guide/sdk37-compat/ecam.md) |

## Compile evidence

The audit covered 75 method families and 312 probes. 32 of 146 legacy call probes failed on the 3.7 SDK. All 124 current-header call probes and 21 field access probes passed. 6 of 21 type-name probes failed.

[Read the method-by-method compile audit](guide/sdk37-compat/compiler_audit.md) · [Inspect failed legacy declarations and current signatures](probe-details.md)

The probes establish compile compatibility under the recorded SDK and compiler. Actual motion and timing are validated separately. This comparison covers the tested project interfaces.
