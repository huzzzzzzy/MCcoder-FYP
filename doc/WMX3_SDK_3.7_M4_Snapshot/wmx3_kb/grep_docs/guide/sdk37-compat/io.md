# IO 类型、事件输入与日志

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

当前项目已编译运行的 C++ 名称为 `wmx3Api::IO`、`IOEventInput`、
`IOEventInput::IOEventInputType` 和 `IOLogInput`。标识符区分大小写。
`IOEventOutput` 的类型名也已通过安装 SDK 的编译检查。
旧文件路径保留，页面中的这些名称已校正。其他字段仍按继承资料标记。

```cpp
// wmx, sourceByte, sourceBit, logChannel are supplied by the caller.
wmx3Api::IO io(&wmx);
wmx3Api::IOEventInput input{};
input.inputFunction = wmx3Api::IOEventInput::IOEventInputType::IOBit;
input.input.ioBit.ioSourceType = wmx3Api::IOSourceType::Output;
input.input.ioBit.byteAddress = sourceByte;
input.input.ioBit.bitAddress = sourceBit;
input.input.ioBit.invert = 0;
unsigned char value = 0;
int result = io.GetOutBit(sourceByte, sourceBit, &value);
```

`GetOutBit` 的接收变量使用 `unsigned char`。检查返回值后使用位值。
`IOBit` 和 `NotIOBit` 的嵌套枚举写法已有成功代码依据。
其他枚举条目保留原始解释，其当前 SDK 可用性需要单独确认。

```cpp
// log, logChannel and output address are supplied by the caller.
wmx3Api::IOLogInput input{};
input.outputSize = 1;
input.outputIOAddress[0].byte = outputByte;
input.outputIOAddress[0].bit = outputBit;
input.outputIOAddress[0].size = 1;
int result = log.SetLog(logChannel, &input);
```

IO 数据通过 `SetLog(channel, &input)` 配置。随后仍需配置日志选项、启动、
停止并确认文件写出。旧 `SetIOLog` 页面已改成迁移入口。
