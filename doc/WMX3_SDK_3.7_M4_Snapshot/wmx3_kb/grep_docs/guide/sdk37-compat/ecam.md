# E-CAM 主从配置与资源释放

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

当前项目在运行库 3.7.0.0 上使用分开的主、从定义。下面展示已编译运行用法的
参数化整理。点数、数组容量、轴号、通道和运动参数由调用方提供。

```cpp
wmx3Api::AdvSync::ECAMMasterData master{};
wmx3Api::AdvSync::ECAMSlaveData slave{};
master.axis = masterAxis;
master.numPoints = pointCount;
master.option.source.type =
    wmx3Api::AdvSync::ECAMSourceType::MasterCommandPos;
slave.masterChannel = channel;
slave.axisSelection.axisCount = 1;
slave.axisSelection.axis[0] = slaveAxis;
slave.numPoints = pointCount;
slave.option.type = wmx3Api::AdvSync::ECAMType::Normal;
slave.option.clutch.type = wmx3Api::AdvSync::ECAMClutchType::None;
slave.option.clutch.simpleCatchUpVelocity = catchUpVelocity;
slave.option.clutch.simpleCatchUpAcc = catchUpAcceleration;
for (unsigned int i = 0; i < pointCount; ++i) {
    master.pos[i] = masterPositions[i];
    slave.pos[i] = slavePositions[i];
}
```

字段为单数 `option` 和数组 `pos[]`。`slave.masterChannel` 指向主定义通道。
`Normal`、`Periodic`、`Repeat` 均有成功程序依据，具体配置和表格应服从任务要求。
先完成初始定位并确认主从轴状态，再依次调用以下接口。每步成功后才执行下一步。

```cpp
// Call forms only. Integrate each call with checked ownership and cleanup.
// sync.SetECAMMaster(channel, &master)
// sync.SetECAMSlave(channel, &slave)
// sync.StartECAM(channel)
```

应用程序分别维护 master-configured、slave-configured、started 三个状态。
中途失败时根据已成功的步骤清理，并保留首次错误。主轴运动成功后，正常释放顺序为
`StopECAM(channel)`、等待停止稳定、`ClearECAMSlave(channel)`、
`ClearECAMMaster(channel)`，逐步检查结果，成功释放后更新对应状态。
已成功程序在 Stop 与 Clear 之间等待 20 ms，该值记录了当前环境的做法。
单圈模式等控制器配置在进入前保存，在释放后恢复。

主轴到位与接口返回成功仍需要配合从轴的实际跟随和最终停止证据。
本页只列已观察到的调用形式，完整 ABI、默认参数和容量常量由安装 SDK 的头文件确定。
旧 `GetECAM` 签名已移至迁移说明，当前 getter 用法待取得证据。
