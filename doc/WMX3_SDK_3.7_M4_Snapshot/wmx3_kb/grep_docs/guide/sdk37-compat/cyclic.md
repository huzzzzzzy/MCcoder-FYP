# CyclicBuffer 命令类型

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

当前已编译程序使用嵌套枚举类型 `CyclicBufferCommandType::T` 声明变量，
使用外层作用域中的枚举值。此项归类为 C++ 类型使用修订。

```cpp
wmx3Api::CyclicBufferCommandType::T commandType =
    wmx3Api::CyclicBufferCommandType::AbsolutePos;
commandType = wmx3Api::CyclicBufferCommandType::RelativePos;
```
