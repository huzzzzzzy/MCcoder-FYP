# M2 逐题工程指导：英文统一入口

当前逐题工程指导统一使用英文。75、77、78题已根据当前3.7.0.0实测接口更新为v3，明确写出主从配置结构、配置/启动/清理链及逐题替换位置；v3现已续跑，三题均编译运行成功，其中77严格通过，75、78严格DTW非零。49题保留v2及原执行结果。

旧中文文件仅作来源档案。旧会话里真正注入过的中文输入、生成代码、编译运行日志、评分和训练来源索引均未改写。下面标为“本次翻译”的英文文本尚未用于新一轮运行；最近15题原有英文文本及其实际运行证据保持原样。

机器入口：[engineering_guidance_en.json](engineering_guidance_en.json)。覆盖37个题号、71份逐题版本及5份通用提示；最新E-CAM指导见[v3说明](ecam_sdk37_guidance_v3/README.md)，接口实测见[3.7验证记录](../../../archive/reference_checks_20261029/records/ecam_current_sdk_v1/README.md)。旧提示词与实际执行记录分别保留；[v3续跑结果](../../../archive/m2_original_records_20261029/records/指导恢复/ecam_guided_v3/README.md)。

## 当前题号入口

请同时核对题面版本和代码停止状态。同一题的新旧指导不可混用。

| 题号 | 英文提示词 | 状态 |
| --- | --- | --- |
| 19 | [task19_resume_en.txt](remaining15_compile_guidance/tasks/task19_resume_en.txt) | 已有英文，原文未改 |
| 32 | [task32_resume_en.txt](recovery_guidance_20261022/tasks/task32_resume_en.txt) | 本次翻译，未重新运行 |
| 38 | [task38_resume_en.txt](remaining15_compile_guidance/tasks/task38_resume_en.txt) | 已有英文，原文未改 |
| 40 | [task40_resume_en.txt](remaining15_compile_guidance/tasks/task40_resume_en.txt) | 已有英文，原文未改 |
| 44 | [task44_resume_en.txt](remaining15_compile_guidance/tasks/task44_resume_en.txt) | 已有英文，原文未改 |
| 49 | [task49_resume_en.txt](failed4_guidance_v2/tasks/task49_resume_en.txt) | 已编译运行；严格未过，变速确认待核实 |
| 64 | [task64_resume_en.txt](task64_continuous_guidance_20261023/task64_resume_en.txt) | 本次翻译，未重新运行 |
| 68 | [task68_resume_en.txt](recovery_guidance_20261022/tasks/task68_resume_en.txt) | 本次翻译，未重新运行 |
| 75 | [task75_resume_en.txt](ecam_sdk37_guidance_v3/tasks/task75_resume_en.txt) | v3已运行；编译运行成功，严格DTW非零，未独立验收 |
| 77 | [task77_resume_en.txt](ecam_sdk37_guidance_v3/tasks/task77_resume_en.txt) | v3已运行；编译运行成功，严格通过 |
| 78 | [task78_resume_en.txt](ecam_sdk37_guidance_v3/tasks/task78_resume_en.txt) | v3已运行；编译运行成功，严格DTW非零，未独立验收 |
| 80 | [task80_resume_en.txt](recovery_guidance_20261022/tasks/task80_resume_en.txt) | 本次翻译，未重新运行 |
| 89 | [task89_resume_en.txt](remaining15_compile_guidance/tasks/task89_resume_en.txt) | 已有英文，原文未改 |
| 111 | [task111_resume_en.txt](remaining15_compile_guidance/tasks/task111_resume_en.txt) | 已有英文，原文未改 |
| 112 | [task112_resume_en.txt](recovery_guidance_20261022/tasks/task112_resume_en.txt) | 本次翻译，未重新运行 |
| 132 | [task132_resume_en.txt](recovery_guidance_20261022/tasks/task132_resume_en.txt) | 本次翻译，未重新运行 |
| 140 | [task140_resume_en.txt](recovery_guidance_20261022/tasks/task140_resume_en.txt) | 本次翻译，未重新运行 |
| 141 | [task141_resume_en.txt](remaining15_compile_guidance/tasks/task141_resume_en.txt) | 已有英文，原文未改 |
| 143 | [task143_resume_en.txt](remaining15_compile_guidance/tasks/task143_resume_en.txt) | 已有英文，原文未改 |
| 199 | [task199_resume_en.txt](recovery_guidance_20261022/tasks/task199_resume_en.txt) | 本次翻译，未重新运行 |
| 200 | [task200_resume_en.txt](remaining15_compile_guidance/tasks/task200_resume_en.txt) | 已有英文，原文未改 |
| 201 | [task201_resume_en.txt](recovery_guidance_20261022/tasks/task201_resume_en.txt) | 本次翻译，未重新运行 |
| 202 | [task202_resume_en.txt](recovery_guidance_20261022/tasks/task202_resume_en.txt) | 本次翻译，未重新运行 |
| 203 | [task203_resume_en.txt](remaining15_compile_guidance/tasks/task203_resume_en.txt) | 已有英文，原文未改 |
| 204 | [task204_resume_en.txt](remaining15_compile_guidance/tasks/task204_resume_en.txt) | 已有英文，原文未改 |
| 229 | [task229_resume_en.txt](training_remaining3_guidance/task229_resume_en.txt) | 本次翻译，未重新运行 |
| 230 | [task230_resume_en.txt](training_remaining3_guidance/task230_resume_en.txt) | 本次翻译，未重新运行 |
| 231 | [engineer_guidance_en.txt](task231_current_resume/engineer_guidance_en.txt) | 本次翻译，未重新运行 |
| 232 | [task232_resume_en.txt](training_remaining3_guidance/task232_resume_en.txt) | 本次翻译，未重新运行 |
| 233 | [task233_resume_en.txt](recovery_guidance_20261022/tasks/task233_resume_en.txt) | 本次翻译，未重新运行 |
| 234 | [task234_resume_en.txt](recovery_guidance_20261022/tasks/task234_resume_en.txt) | 本次翻译，未重新运行 |
| 283 | [task283_resume_en.txt](recovery_guidance_20261022/tasks/task283_resume_en.txt) | 本次翻译，未重新运行 |
| 284 | [task284_resume_en.txt](recovery_guidance_20261022/tasks/task284_resume_en.txt) | 本次翻译，未重新运行 |
| 285 | [task285_resume_en.txt](recovery_guidance_20261022/tasks/task285_resume_en.txt) | 本次翻译，未重新运行 |
| 286 | [task286_resume_en.txt](recovery_guidance_20261022/tasks/task286_resume_en.txt) | 本次翻译，未重新运行 |
| 287 | [task287_resume_en.txt](recovery_guidance_20261022/tasks/task287_resume_en.txt) | 本次翻译，未重新运行 |
| 288 | [task288_resume_en.txt](recovery_guidance_20261022/tasks/task288_resume_en.txt) | 本次翻译，未重新运行 |

## 版本档案与通用提示

- [原19题英文入口](recovery_guidance_20261022/README.md)：包含旧64题、旧231题和112题v5.1。当前新版64/231题使用上表入口。
- [历史版本英文目录](historical_guidance_en/README.md)：包括19份v1草案、112题v2/v3/v4/v5、v4释放补充提示，以及231题独立重跑指导。旧参数和已知局限按原文保留，只作追溯。
- [中文原稿及旧清单快照](archive/chinese_guidance_before_english/README.md)：旧实验使用语言及执行结果以原运行记录为准。
- [首次英文整理核验快照](english_translation_verification.json)：记录首次翻译的覆盖、语言、技术值及哈希检查；本次4题修订另见新版目录中的核验。

5份通用提示均为可选项，无需全部叠加到逐题指导：

- [nudge_during_task_en.txt](recovery_guidance_20261022/nudge_during_task_en.txt)
- [focus_retrieval_en.txt](recovery_guidance_20261022/focus_retrieval_en.txt)
- [after_compaction_en.txt](recovery_guidance_20261022/after_compaction_en.txt)
- [resume_after_budget_en.txt](recovery_guidance_20261022/resume_after_budget_en.txt)
- [finish_task_body_en.txt](recovery_guidance_20261022/finish_task_body_en.txt)
