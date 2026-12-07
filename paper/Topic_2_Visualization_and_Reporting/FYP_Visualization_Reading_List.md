# FYP Topic 2 · Visual Reports for MCCoder

The original collection was downloaded on 2026-11-25. Page counts refer to the local copies of the main papers.

The FYP topic extends MCCoder's code generation and evaluation workflow with reporting. A practical first prototype could compare methods on the same tasks, then let readers click a chart point or a sentence in the report to inspect the underlying task result, generated code, compilation output, execution log or semantic verdict where available.

## Reading order

1. **TableTale** shows how a sentence can point directly to the table cells that support it.
2. **ExperimentLens and AgentLens** cover comparison across runs and inspection of individual run timelines. **VizTA** shows how readers can select a chart element and ask about it.
3. **Calliope** shows how to turn structured data into a report with charts and captions.
4. **VisEval and VisText** provide evaluation ideas for generated charts and their captions.

## From the M6 prototype to a student project

| Direction | What to build first | Where to start reading |
| --- | --- | --- |
| Single-task reports with source links | For each motion or I/O claim, record the run, log file, signal, and cycle range that support it. Generate a spatial path for motion or a shared cycle plot for I/O, and state when a required signal is missing. | [TableTale §4–5](01_Wang_2026_TableTale.pdf) for links between claims and specific evidence. [Calliope §4](04_Shi_2021_Calliope.pdf) for choosing a chart based on the finding it should convey. |
| Cross-run comparison and diagnosis | Match runs by task ID, compare the recorded outcomes, and let readers open the evidence for a task. For failed or multi-step tasks, add a timeline of the stages actually recorded. | [ExperimentLens §3–4](09_Maroulis_2025_ExperimentLens.pdf) for run comparison and drill-down. [AgentLens §5–7](07_Lu_2025_AgentLens.pdf) for timeline views and evaluation. |

### Proposed evaluation

1. **Technical evaluation.** Select cases covering motion, triggered I/O, failed runs, and missing logs. Build a reference sheet from the task specification and original logs with expected statuses, values, sources, and missing signals. On the same saved inputs, compare direct generation and tool-assisted generation with the same model. Report the fraction of checked claims that match the reference, the fraction of links that lead to supporting evidence, and per-report checks for figure rendering, correct data and axes, and legibility. Record how often each method identifies missing evidence correctly. VisEval evaluates generated charts along the dimensions of validity, legality, and readability. The claim and evidence checks adapt that approach to a WMX3 report. [VisEval §4.2](10_Chen_2024_VisEval.pdf)
2. **Reader study.** Prepare equivalent reports with the same figures and underlying logs. In one version, a claim links directly to its evidence. In the other, the same sources appear in a list. Each participant uses both versions on comparable tasks, with version order and cases balanced. Ask readers to explain a result, verify a number, and find the supporting log. For example, ask them to locate the record showing where output 0.6 switched on in the Task 73 run. Score the answer, the chosen evidence, and time to verify. TableTale used 24 participants and balanced conditions and paper excerpts. VizTA provides supplementary examples of scoring answers to chart questions and open-ended explanations. [TableTale §6.1](01_Wang_2026_TableTale.pdf) · [VizTA §6.1](02_Wang_2025_VizTA.pdf)

For a general design reference, Munzner's nested model starts with the domain task and data, then moves to visual encoding and implementation. It also relates each design level to a different kind of validation. [A Nested Model for Visualization Design and Validation](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/)

## Downloaded papers

| Paper | Venue | Local version | Application to MCCoder | Sources |
| --- | --- | --- | --- | --- |
| [TableTale](01_Wang_2026_TableTale.pdf) · Liangwei Wang et al. | CHI 2026 | arXiv v1, 17 pages | Link a report sentence to the result rows and cells that support it. | [Publication](https://doi.org/10.1145/3772318.3791534), [Downloaded PDF](https://arxiv.org/pdf/2602.22908v1) |
| [VizTA](02_Wang_2025_VizTA.pdf) · Liangwei Wang et al. | EuroVis 2025 / Computer Graphics Forum | Journal PDF from the research group, 12 pages | Let readers select a chart region and receive an explanation that points back to the relevant marks. | [Publication](https://doi.org/10.1111/cgf.70110), [Downloaded PDF](https://hkust-cival.com/publication/2025_vizta/assets/paper.pdf) |
| [DataMagic](03_Xie_2026_DataMagic.pdf) · Yupeng Xie et al., including Liangwei Wang | IEEE VIS 2026 | arXiv v1, 28 pages | Generate a narrated explainer video from saved MCCoder results, synchronizing the narration with charts and keeping numerical claims tied to the run data. | [Conference](https://ns60.ieeevis.org/year/2026/program/paper/abfb5c85-9b5b-4248-9a25-3251a0c17f09/), [Downloaded PDF](https://arxiv.org/pdf/2609.33403v1) |
| [Calliope](04_Shi_2021_Calliope.pdf) · Danqing Shi et al. | IEEE TVCG 2021 | arXiv v1, 11 pages | Select meaningful comparisons from a structured result table, then pair each observation with a chart and caption. | [Publication](https://doi.org/10.1109/TVCG.2020.3030403), [Downloaded PDF](https://arxiv.org/pdf/2010.09975v1) |
| [VizFlow](05_Sultanum_2021_VizFlow.pdf) · Nicole Sultanum et al. | CHI 2021 | Conference-formatted PDF from the author, 17 pages | Build a report that highlights corresponding chart elements as the reader moves through the text. | [Publication](https://doi.org/10.1145/3411764.3445354), [Downloaded PDF](https://nicksultanum.github.io/web/files/pubs/2021-vizflow.pdf) |
| [VisText](06_Tang_2023_VisText.pdf) · Benny J. Tang, Angie Boggust and Arvind Satyanarayan | ACL 2023 | Research-group PDF, 29 pages | Use its benchmark design to plan checks for whether chart captions describe the plot and report key statistics accurately. | [Publication](https://aclanthology.org/2023.acl-long.401/), [Downloaded PDF](https://vis.csail.mit.edu/pubs/vistext.pdf) |
| [AgentLens](07_Lu_2025_AgentLens.pdf) · Jiaying Lu et al. | IEEE TVCG 2025 | arXiv v1, 17 pages | Turn a task run into an expandable timeline of generation, compilation, execution, repair and review events. | [Publication](https://doi.org/10.1109/TVCG.2024.3394053), [Downloaded PDF](https://arxiv.org/pdf/2402.08995v1) |
| [ExperimentLens](09_Maroulis_2025_ExperimentLens.pdf) · Stavros Maroulis et al. | VLDB 2025 GuideAI Workshop | Proceedings PDF, 4 pages | Compare saved MCCoder runs side by side and let readers explore the data and outputs behind the aggregate results. | [Publication record](https://www.sintef.no/en/publications/publication/019c0930e57f-d048b26e-1bfd-4462-8443-bb8afe52429f/), [Downloaded PDF](https://www.vldb.org/2025/Workshops/VLDB-Workshops-2025/GuideAI/GuideAI25_4.pdf) |
| [VisEval](10_Chen_2024_VisEval.pdf) · Nan Chen et al. | IEEE VIS 2024 | Conference PDF, 11 pages | Check that report figures render, represent the requested data and aggregation, and remain legible. | [Conference](https://content-staging.ieeevis.org/year/2024/paper_v-full-1332.html), [Downloaded PDF](https://ieeevis.b-cdn.net/vis_2024/pdfs/v-full-1332.pdf) |

## Project background

[HAM-RAG](08_Li_2026_HAM_RAG_APIEMS.pdf) informs the industrial reporting direction. Use it to retrieve relevant passages and original figures together from the illustrated WMX3 SDK reference. Generated explanations should preserve the meaning of the manual, including technical conditions and units, and link back to the source section and figure.

