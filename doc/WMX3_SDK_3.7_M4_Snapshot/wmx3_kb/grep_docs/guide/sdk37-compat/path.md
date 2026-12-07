# 路径、等待与 Windows C++ 使用注意

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

`Motion::Wait` 的 `AxisSelection*` 重载需要可变的本地对象，调用时保留原型要求。
三维路径的中间点字段为 `circleIntermediateTarget`，旋转路径中使用 `centerPos`。
按具体命令结构选择字段。

路径完成检查需要先观察有效的点数或已开始执行状态，再核对执行计数与预期数量，
避免用初始零值相等结束等待。等待和日志写出均设置有限期限。

Windows 头文件可能定义 `max` 宏。已有修复使用 `(std::max)(a, b)` 避开宏展开。
本组还包含通用 C++ 用法修订，按编译器和具体结构核对。
