# 常用 API 编译核验与迁移

Reference edition: sdk37-compat-r2
Compatibility status: compile_checked_signatures
TOC: Project compatibility > SDK 3.7

本次核验覆盖 75 个常用方法族、312 项探针。
当前头文件的 124 项调用与 21 项字段检查通过。旧写法中 32 项调用和 6 个类型名失败。

## 类型名称

- `Io`、`IoLogInput`、`IoEventInput`、`IoEventOutput` 分别使用 `IO`、`IOLogInput`、`IOEventInput`、`IOEventOutput`。
- `Motion::TriggerPosCommand` 的迁移使用 `Motion::PosCommand` 和 `TriggerEvents`。
- E-CAM 使用 `ECAMMasterData` 与 `ECAMSlaveData` 分别配置。

## 触发重载与参数顺序

线性插补、样条等接口的部分 `Trigger*` 重载已失效。根据对应方法的当前声明使用 `TriggerEvents*`。
PVT、PT、VT、二维和三维路径插补的扩展参数调用中，触发事件参数位于附加命令参数之后。
部分方法还提供只传命令与事件的短形式，具体重载以对应页面为准。

## 旋转路径启动

指定启动位置或点号的旧标量重载改用 `AdvMotion::PathIntplWithRotationStartOptions`。
该对象以 const 引用传给 `StartPathIntplWithRotation`，触发事件参数按当前声明传入。
本次检查验证对象作为参数的类型兼容性。对象配置和实际运动效果需要按任务单独核验。

## 已核验方法

- [wmx3Api::Motion::Wait](../../api/wmx3Api/Motion/Wait.md)
- [wmx3Api::Motion::StartPos](../../api/wmx3Api/Motion/StartPos.md)
- [wmx3Api::EventControl::EnableEvent](../../api/wmx3Api/EventControl/EnableEvent.md)
- [wmx3Api::EventControl::RemoveEvent](../../api/wmx3Api/EventControl/RemoveEvent.md)
- [wmx3Api::EventControl::SetEvent](../../api/wmx3Api/EventControl/SetEvent.md)
- [wmx3Api::IO::SetOutBit](../../api/wmx3Api/Io/SetOutBit.md)
- [wmx3Api::CoreMotion::GetStatus](../../api/wmx3Api/CoreMotion/GetStatus.md)
- [wmx3Api::IO::GetOutBit](../../api/wmx3Api/Io/GetOutBit.md)
- [wmx3Api::AdvMotion::StartPathIntpl3DPos](../../api/wmx3Api/AdvMotion/StartPathIntpl3DPos.md)
- [wmx3Api::Motion::StartLinearIntplPos](../../api/wmx3Api/Motion/StartLinearIntplPos.md)
- [wmx3Api::AdvMotion::CreateSplineBuffer](../../api/wmx3Api/AdvMotion/CreateSplineBuffer.md)
- [wmx3Api::AdvMotion::FreeSplineBuffer](../../api/wmx3Api/AdvMotion/FreeSplineBuffer.md)
- [wmx3Api::AdvMotion::StartCSplinePos](../../api/wmx3Api/AdvMotion/StartCSplinePos.md)
- [wmx3Api::ApiBuffer::CreateApiBuffer](../../api/wmx3Api/ApiBuffer/CreateApiBuffer.md)
- [wmx3Api::ApiBuffer::EndRecordBufferChannel](../../api/wmx3Api/ApiBuffer/EndRecordBufferChannel.md)
- [wmx3Api::ApiBuffer::Execute](../../api/wmx3Api/ApiBuffer/Execute.md)
- [wmx3Api::ApiBuffer::FreeApiBuffer](../../api/wmx3Api/ApiBuffer/FreeApiBuffer.md)
- [wmx3Api::ApiBuffer::Halt](../../api/wmx3Api/ApiBuffer/Halt.md)
- [wmx3Api::ApiBuffer::StartRecordBufferChannel](../../api/wmx3Api/ApiBuffer/StartRecordBufferChannel.md)
- [wmx3Api::ApiBuffer::Wait](../../api/wmx3Api/ApiBuffer/Wait.md)
- [wmx3Api::Config::SetSingleTurn](../../api/wmx3Api/Config/SetSingleTurn.md)
- [wmx3Api::EventControl::GetEventOption](../../api/wmx3Api/EventControl/GetEventOption.md)
- [wmx3Api::Motion::StartMov](../../api/wmx3Api/Motion/StartMov.md)
- [wmx3Api::Motion::Stop](../../api/wmx3Api/Motion/Stop.md)
- [wmx3Api::AdvMotion::AddPathIntplWithRotationCommand](../../api/wmx3Api/AdvMotion/AddPathIntplWithRotationCommand.md)
- [wmx3Api::AdvMotion::CreatePathIntplWithRotationBuffer](../../api/wmx3Api/AdvMotion/CreatePathIntplWithRotationBuffer.md)
- [wmx3Api::AdvMotion::FreePathIntplWithRotationBuffer](../../api/wmx3Api/AdvMotion/FreePathIntplWithRotationBuffer.md)
- [wmx3Api::AdvMotion::GetPathIntplWithRotationStatus](../../api/wmx3Api/AdvMotion/GetPathIntplWithRotationStatus.md)
- [wmx3Api::AdvMotion::SetPathIntplWithRotationConfiguration](../../api/wmx3Api/AdvMotion/SetPathIntplWithRotationConfiguration.md)
- [wmx3Api::AdvMotion::StartPathIntplWithRotation](../../api/wmx3Api/AdvMotion/StartPathIntplWithRotation.md)
- [wmx3Api::ApiBuffer::GetStatus](../../api/wmx3Api/ApiBuffer/GetStatus.md)
- [wmx3Api::Motion::StartPVT](../../api/wmx3Api/Motion/StartPVT.md)
- [wmx3Api::AdvMotion::StartPathIntplPos](../../api/wmx3Api/AdvMotion/StartPathIntplPos.md)
- [wmx3Api::AdvMotion::AddPathIntplLookaheadCommand](../../api/wmx3Api/AdvMotion/AddPathIntplLookaheadCommand.md)
- [wmx3Api::AdvMotion::CreatePathIntplLookaheadBuffer](../../api/wmx3Api/AdvMotion/CreatePathIntplLookaheadBuffer.md)
- [wmx3Api::AdvMotion::FreePathIntplLookaheadBuffer](../../api/wmx3Api/AdvMotion/FreePathIntplLookaheadBuffer.md)
- [wmx3Api::AdvMotion::GetPathIntplLookaheadStatus](../../api/wmx3Api/AdvMotion/GetPathIntplLookaheadStatus.md)
- [wmx3Api::AdvMotion::SetPathIntplLookaheadConfiguration](../../api/wmx3Api/AdvMotion/SetPathIntplLookaheadConfiguration.md)
- [wmx3Api::AdvMotion::StartPathIntplLookahead](../../api/wmx3Api/AdvMotion/StartPathIntplLookahead.md)
- [wmx3Api::AdvSync::ClearECAMMaster](../../api/wmx3Api/AdvSync/ClearECAMMaster.md)
- [wmx3Api::AdvSync::ClearECAMSlave](../../api/wmx3Api/AdvSync/ClearECAMSlave.md)
- [wmx3Api::AdvSync::SetECAMMaster](../../api/wmx3Api/AdvSync/SetECAMMaster.md)
- [wmx3Api::AdvSync::SetECAMSlave](../../api/wmx3Api/AdvSync/SetECAMSlave.md)
- [wmx3Api::AdvSync::StartECAM](../../api/wmx3Api/AdvSync/StartECAM.md)
- [wmx3Api::AdvSync::StopECAM](../../api/wmx3Api/AdvSync/StopECAM.md)
- [wmx3Api::AdvancedMotion::ErrorToString](../../api/wmx3Api/AdvancedMotion/ErrorToString.md)
- [wmx3Api::ApiBuffer::SetOptions](../../api/wmx3Api/ApiBuffer/SetOptions.md)
- [wmx3Api::Config::GetLimitParam](../../api/wmx3Api/Config/GetLimitParam.md)
- [wmx3Api::EventControl::GetPSOStatus](../../api/wmx3Api/EventControl/GetPSOStatus.md)
- [wmx3Api::EventControl::SetPSOConfig](../../api/wmx3Api/EventControl/SetPSOConfig.md)
- [wmx3Api::EventControl::StartPSO](../../api/wmx3Api/EventControl/StartPSO.md)
- [wmx3Api::EventControl::StopPSO](../../api/wmx3Api/EventControl/StopPSO.md)
- [wmx3Api::Config::GetHomeParam](../../api/wmx3Api/Config/GetHomeParam.md)
- [wmx3Api::Config::SetHomeParam](../../api/wmx3Api/Config/SetHomeParam.md)
- [wmx3Api::Home::StartHome](../../api/wmx3Api/Home/StartHome.md)
- [wmx3Api::CyclicBuffer::AddCommand](../../api/wmx3Api/CyclicBuffer/AddCommand.md)
- [wmx3Api::CyclicBuffer::CloseCyclicBuffer](../../api/wmx3Api/CyclicBuffer/CloseCyclicBuffer.md)
- [wmx3Api::CyclicBuffer::OpenCyclicBuffer](../../api/wmx3Api/CyclicBuffer/OpenCyclicBuffer.md)
- [wmx3Api::IO::GetInBit](../../api/wmx3Api/Io/GetInBit.md)
- [wmx3Api::Motion::StartPT](../../api/wmx3Api/Motion/StartPT.md)
- [wmx3Api::Motion::StartVT](../../api/wmx3Api/Motion/StartVT.md)
- [wmx3Api::AxisControl::ClearAmpAlarm](../../api/wmx3Api/AxisControl/ClearAmpAlarm.md)
- [wmx3Api::AxisControl::ClearAxisAlarm](../../api/wmx3Api/AxisControl/ClearAxisAlarm.md)
- [wmx3Api::AxisControl::SetServoOn](../../api/wmx3Api/AxisControl/SetServoOn.md)
- [wmx3Api::Log::GetLogOption](../../api/wmx3Api/Log/GetLogOption.md)
- [wmx3Api::Log::SetLog](../../api/wmx3Api/Log/SetLog.md)
- [wmx3Api::Log::SetLogFilePath](../../api/wmx3Api/Log/SetLogFilePath.md)
- [wmx3Api::Log::SetLogOption](../../api/wmx3Api/Log/SetLogOption.md)
- [wmx3Api::Log::StartLog](../../api/wmx3Api/Log/StartLog.md)
- [wmx3Api::Log::StopLog](../../api/wmx3Api/Log/StopLog.md)
- [wmx3Api::WMX3Api::CloseDevice](../../api/wmx3Api/WMX3Api/CloseDevice.md)
- [wmx3Api::WMX3Api::CreateDevice](../../api/wmx3Api/WMX3Api/CreateDevice.md)
- [wmx3Api::WMX3Api::SetDeviceName](../../api/wmx3Api/WMX3Api/SetDeviceName.md)
- [wmx3Api::WMX3Api::StartCommunication](../../api/wmx3Api/WMX3Api/StartCommunication.md)
- [wmx3Api::WMX3Api::StopCommunication](../../api/wmx3Api/WMX3Api/StopCommunication.md)

编译证据与头文件哈希记录于 `_meta/compiler_audit.json`。运行行为另行记录。
