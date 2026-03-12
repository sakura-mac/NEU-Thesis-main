# DyLB-IVF 论文 · 引用与全文审核报告

**审核日期**：2025-03-02  
**范围**：全部引用（ref.bib + 正文 \cite/\citep）、各章结构与表述一致性、与既有 REF 建议的符合度。

---

## 一、引用完整性

### 1.1 引用键与 ref.bib 对应

- **ref.bib 条目**：ref1–ref81，共 **81 条**。
- **正文引用**：已对 `Chap_Intro.tex`、`Chap_Related.tex`、`Chap_SingleOpt.tex`、`Chap_ParallelOpt.tex`、`Chap_Experiment.tex`、`Chap_Conclusion.tex` 做全文 grep，所有出现的 `\cite`/`\citep` 键均为 **ref1–ref81** 中的某一子集。
- **结论**：**无“引用不存在的 key”**；所有被引键均在 `MyThesis/Biblio/ref.bib` 中有对应条目。

### 1.2 未被引用的文献

- 对 ref1–ref81 逐条核对正文引用情况，**81 条均至少在正文或附录中被引用至少一次**。
- **结论**：**无未被引用的冗余条目**；ref.bib 与正文引用一致。

### 1.3 关键条目核对（正文表述 vs ref.bib）

| 引用键 | ref.bib 内容概要 | 正文表述 | 结论 |
|--------|------------------|----------|------|
| ref9 | Zhao et al., ICDE 2024, Efficient Approximate MIPS over Sparse Vectors | SOSIA，Min-Hash 签名/块级筛选 | 一致（该文即 SOSIA 方法，含 Min-Hash 索引） |
| ref18 | Chen et al., VLDB 2025, MIPS is Query-Scaled NN (PSP) | PSP，MIPS 等价为查询缩放近邻、图结构 | 一致 |
| ref26 | Mageirakos et al., PVLDB 2025, Cracking Vector Search Indexes | CrackIVF，自适应分区索引 | 一致（CrackIVF 为该文方法/系统名） |
| ref7 | Bruch et al., SIGIR 2024, SEISMIC | SEISMIC/Seismic，几何分块、仅存 ID | 一致 |
| ref13 | Mallia et al., SIGIR 2024, Block-Max Pruning | BMP，块级动态剪枝 | 一致 |
| ref14/15/16/17 | FARGO, BanditMIPS, PipeRAG, RankRAG | 正文与 REF_引用建议中的介绍一致 | 一致 |

---

## 二、按章节的引用分布与表述

### 2.1 第一章 绪论（Chap_Intro.tex）

- **引用**：ref2, ref44, ref54, ref16, ref17, ref51, ref45, ref35, ref38, ref36, ref39, ref1, ref57, ref56, ref78, ref5, ref25, ref19, ref22, ref61, ref43, ref46, ref37, ref49, ref10, ref60, ref27, ref42, ref67, ref66, ref64, ref8, ref24, ref9, ref55, ref75, ref77, ref76, ref79, ref20, ref21, ref26, ref65 等。
- **表述**：RAG 背景、两阶段检索、稀疏/稠密表示、MIPS 与倒排、国内外工作（含 Yan 等 ref23、FARGO/PSP/BanditMIPS、Seismic/BMP/SOSIA 等）、检索预训练与 RAG 系统、教材与概率框架、向量库/工具包。
- **结论**：与 REF_引用位置与表述建议中“绪论”部分一致；未发现虚构对比或夸大；国内表述为“Yan 等\citep{ref23} 在 SIGIR 上系统研究了稠密检索的规模规律”，有据可查。

### 2.2 第二章 相关工作（Chap_Related.tex）

- **引用**：覆盖 ref10, ref39, ref35, ref38, ref50, ref62, ref80, ref63, ref68, ref74, ref23, ref1, ref61, ref43, ref46, ref52, ref66, ref59, ref27, ref28, ref14, ref18, ref15, ref3, ref40, ref53, ref48, ref36, ref69, ref29, ref31, ref32, ref33, ref34, ref16, ref17, ref30, ref25, ref19, ref22, ref55, ref75, ref77, ref70, ref2, ref4, ref5, ref6, ref42, ref67, ref47, ref7, ref13, ref8, ref28, ref24, ref64, ref73, ref9, ref41, ref72, ref81, ref20, ref21, ref26, ref65, ref76, ref79 等。
- **结构**：稀疏向量检索与 Sparse-AMIPS → 倒排索引优化与稀疏检索系统 → 块级剪枝与动态早停 → 并行调度；与 REF 建议的“按主题组织”一致。
- **对比表述**：FARGO/PSP/BanditMIPS、BMP/Seismic、PipeRAG/RankRAG、SOSIA 等与本文的对比均限于**技术路线、层次、目标**差异，未出现未做实验的“优于/不如”宣称。
- **结论**：符合“完全真实、合理介绍与对比”的要求。

### 2.3 第三章 单线程优化（Chap_SingleOpt.tex）

- **引用**：ref71, ref48, ref43, ref7, ref51, ref45, ref37。
- **表述**：向量化/缓存友好与值存储倒排、两阶段检索与 BEIR 等，与 ref.bib 内容一致。
- **结论**：无问题。

### 2.4 第四章 多线程优化（Chap_ParallelOpt.tex）

- **引用**：ref41, ref72, ref7, ref13, ref81。
- **表述**：work-stealing deque（Chase-Lev）、弱内存模型正确性、倒排列表与缓存局部性、DAG 调度理论，与 ref.bib 一致。
- **结论**：无问题。

### 2.5 第五章 系统实现（Chap_Implementation.tex）

- **引用**：无 \cite/\citep。
- **结论**：若需在“与现有系统对比”处补充 RAG 系统层工作（如 PipeRAG），可酌情增加 ref16 等，非必须。

### 2.6 第六章 实验与分析（Chap_Experiment.tex）

- **引用**：ref11, ref12, ref1, ref37, ref49, ref7。
- **表述**：NQ、MS MARCO、SPLADE、BEIR、MIRACL、SEISMIC 等数据集与基线，与 ref.bib 一致。
- **结论**：无问题；未发现未实现对比的宣称。

### 2.7 第七章 总结与展望（Chap_Conclusion.tex）

- **引用**：ref48, ref20, ref21, ref26, ref58, ref40, ref53, ref51, ref45, ref44, ref78, ref16, ref17, ref25, ref22, ref27, ref37, ref49 等。
- **表述**：GPU/异构、分布式、压缩、RAG 集成等展望中引用 FARGO/BanditMIPS、PipeRAG/RankRAG、CrackIVF 等仅作**未来方向**，未声称已优于或已做对比。
- **结论**：与 REF 建议的“不足与未来工作”表述一致。

---

## 三、论文结构与内容审查

### 3.1 结构

- **主流程**：Frontpages → Abstract → TOC → Mainmatter（绪论 → 相关工作 → 单线程优化 → 多线程优化 → 系统实现 → 实验与分析 → 总结与展望）→ Appendix → Backmatter（参考文献）。
- **结论**：结构完整，章节顺序合理。

### 3.2 逻辑与一致性

- **问题定义**：Sparse-AMIPS、倒排索引、三类瓶颈（冗余访存、空计算、负载不均衡）在绪论与相关工作中一致。
- **方法**：值存储倒排、Block-Partitioning、LMRP、工作窃取与 Guided 调度在第三、四、五章与实验、结论中的归纳一致。
- **实验**：基线（SEISMIC、PYANNS）、数据集（NQ、SPLADE-FULL、RANDOM-5M）、指标（QPS、Recall@k、构建时间等）与结论中的数字和表述一致。
- **结论**：未发现前后矛盾或与实验不符的结论。

### 3.3 与 REF_引用位置与表述建议的符合度

- **绪论**：已包含 PipeRAG(ref16)、RankRAG(ref17)、FARGO(ref14)、BanditMIPS(ref15) 等国际工作；国内仅具体点名已入 ref.bib 的 Yan 等(ref23)，符合“不具体点名未在 ref.bib 中的论文”的建议。
- **相关工作**：按“稀疏检索与 Sparse-AMIPS → 倒排索引优化 → 剪枝与近似 → 并行调度”组织；FARGO/PSP/BanditMIPS、BMP/Seismic、PipeRAG/RankRAG、SOSIA 等的介绍与对比均属技术路线/层次差异，符合“只写技术路线、层次、目标的差异”的要求。
- **实验**：仅写实际做了的对比（如 SEISMIC）；未发现未实现的“优于 FARGO/BanditMIPS”等表述。
- **总结与展望**：将 FARGO、BanditMIPS、PipeRAG、RankRAG 等作为未来方向提及，符合“不声称已做或已优于这些工作”的建议。

---

## 四、细节与可选改进

### 4.1 ref.bib 格式

- **ref16 (PipeRAG, KDD 2025)**：若会议尚未出版，可暂时省略 `pages` 或会后补全；当前 ref.bib 中 ref16 无 pages，可接受。
- **ref17 (RankRAG, NeurIPS 2024)**：若 bst 不强制页码，可保持现状；需要时可从会议 proceedings 补全页码。
- **PVLDB 条目**：ref14, ref18, ref20, ref21, ref26 等以 `@article` + `journal = {Proceedings of the VLDB Endowment}` 表示，符合常规做法。

### 4.2 正文可选的轻量改进

- **第五章**：若增加一小段“与现有 RAG 系统/检索引擎的定位对比”，可补充 1 处 \citep{ref16} 或 \citep{ref7}，说明本文聚焦检索引擎层；当前无引用也可接受。
- **专有名词大小写**：正文中 “Seismic” / “SEISMIC” 混用（如 Chap_Intro 与 Chap_Related）；建议统一为 **SEISMIC**（与 ref7 会议论文常用写法一致），或按原文标题统一。

### 4.3 未发现的问题

- 未发现引用键拼写错误、缺括号或错误的多引用合并。
- 未发现将同一文献以不同 key 重复列入 ref.bib 的情况。
- 未发现与 REF_检索与评估报告、REF_引用位置与表述建议相冲突的表述。

---

## 五、审核结论汇总

| 项目 | 结果 |
|------|------|
| 引用键是否均存在于 ref.bib | 是 |
| 是否存在未被引用的 ref.bib 条目 | 否（81 条均被引用） |
| 关键条目（ref9/ref18/ref26/ref7/ref13 等）正文表述与 ref.bib 是否一致 | 是 |
| 是否遵守“真实对比、不虚构、不未证宣称” | 是 |
| 与 REF_引用位置与表述建议的符合度 | 高 |
| 论文章节结构与逻辑一致性 | 良好 |

**总体结论**：引用与正文审核通过。所有引用均在 ref.bib 中有对应条目且无冗余条目；关键文献的正文表述与 ref.bib 一致；与既有 REF 建议相符；仅建议统一 “Seismic/SEISMIC” 写法，以及可选的第五章 1 处补充引用与 KDD’25/NeurIPS’24 页码补全。

---

*本报告基于当前 MyThesis 目录下 .tex 与 ref.bib 内容生成；若后续增删引用或修改章节，建议重新做一次局部核对。*
