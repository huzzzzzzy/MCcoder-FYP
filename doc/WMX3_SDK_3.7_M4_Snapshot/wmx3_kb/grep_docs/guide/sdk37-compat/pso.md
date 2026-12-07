# PSO 设置待应用

Reference edition: sdk37-compat-r2
Compatibility status: evidence_backed_usage
TOC: Project compatibility > SDK 3.7

本页根据训练阶段成功程序整理，示例为参数化片段，调用方检查返回值并处理资源释放。
本轮验证为静态检查，执行依据见 `_meta/evidence.json`。

当前运行环境出现过返回码 1557，提示 Previous setting changes are still being
applied。成功程序只对这个暂态结果进行有限次数、带间隔的重试。
其余错误立即上报，超过期限仍未成功时返回失败。
记录中使用的重试次数属于该程序的策略，调用方应在总运行预算内设置上限。
