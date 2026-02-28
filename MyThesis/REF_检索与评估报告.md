# DyLB-IVF 论文 · 文献检索与评估报告

**说明**：仅做检索与评估，不修改正文与现有参考文献。新增引用时仅考虑**近三年（2023–2025）且 CCF-A 或 CCF-B** 的论文。

---

## 一、相关 CCF 分级（与本文相关方向）

| 级别 | 会议/期刊示例（信息检索、数据库、系统） |
|------|----------------------------------------|
| **CCF-A** | SIGIR, VLDB, SIGMOD, ICDE, SIGKDD, NeurIPS, ICML, ASPLOS, OSDI, SOSP |
| **CCF-B** | CIKM, WSDM, PODS, RecSys, EDBT, ICDT, ECIR（部分方向） |

*注：具体以最新 CCF 目录为准；期刊如 JMLR、TPAMI、TODS 等多为 A 类。*

---

## 二、现有参考文献（ref1–ref12）概览

| 编号 | 主题 | 会议/期刊 | 年份 | 与 DyLB-IVF 关系 |
|------|------|-----------|------|------------------|
| ref1 | SPLADE | SIGIR | 2021 | 稀疏表示与检索基础 |
| ref2 | RAG | NeurIPS | 2020 | RAG 应用背景 |
| ref3 | HNSW | IEEE TPAMI | 2018 | 图索引对比、稀疏场景局限 |
| ref4 | RAG 方法综述 | 期刊 | 2025 | RAG 背景 |
| ref5 | Accelerating RAG | ASPLOS | 2025 | RAG 系统/硬件协同 |
| ref6 | RAG Query Selection | ICTIR | 2025 | RAG 检索优化 |
| ref7 | SEISMIC（倒排索引） | SIGIR | 2024 | **直接对比基线** |
| ref8 | BMP（Block-Max Pruning） | SIGIR | 2023 | 块级剪枝、可对比 |
| ref9 | SOSIA | SIGIR | 2022 | 稀疏向量 ANN、MinHash |
| ref10 | MIPS 理论与方法 | JMLR | 2018 | 问题定义与理论 |
| ref11 | Natural Questions | TACL | 2019 | 数据集 |
| ref12 | MSMARCO | EMNLP | 2018 | 数据集 |

**结论**：现有 12 条已覆盖主要基线（SEISMIC）、剪枝/索引（BMP、SOSIA）、RAG 与数据集；无需改动，仅作新增时的对照。

---

## 三、候选新增文献（2023–2025，CCF-A/CCF-B）

### 3.1 稀疏检索 / 倒排索引（与第三章、第六章最相关）

| 文献 | 作者 | 会议/期刊 | 年份 | CCF | 与 DyLB-IVF 相关性 | 建议引用位置 |
|------|------|-----------|------|-----|--------------------|--------------|
| **Faster Learned Sparse Retrieval with Block-Max Pruning** (PULSE/BMP’24) | Mallia, Suel, Tonellotto | SIGIR | 2024 | A | 与 ref8（BMP’23）同系列；块级动态剪枝、early termination，与本文 Block-Partitioning + LMRP 可对比 | 相关工作·剪枝与近似策略；或实验对比 |
| **Efficient Inverted Indexes for Approximate Retrieval over Learned Sparse Representations** | Bruch et al. | SIGIR | 2024 | A | **即 SEISMIC，已为 ref7** | 已引用 |
| **DeeperImpact: Optimizing Sparse Learned Index Structures** | (待核实) | (待核实) | 2024? | — | 若为 SIGIR/VLDB 等 A/B 则可作为索引结构优化对比 | 待核实后决定 |
| **Optimizing Guided Traversal for Fast Learned Sparse Retrieval** | (Guided traversal) | (需核实是否 CCF-A/B) | 2023? | — | 与本文“Guided 调度”可区分：其为索引遍历策略 | 若为 CCF-A/B 可放相关工作 |

### 3.2 向量检索 / MIPS / ANN（与问题定义、图索引对比相关）

| 文献 | 作者 | 会议/期刊 | 年份 | CCF | 与 DyLB-IVF 相关性 | 建议引用位置 |
|------|------|-----------|------|-----|--------------------|--------------|
| **MIPS / 图检索** (VLDB’25, PSP 等) | Chen et al. | VLDB | 2025 | A | 将 MIPS 等价为 query-scaled NN、图索引；与本文倒排路线形成对比 | 相关工作·稀疏检索与 Sparse-AMIPS |
| **FARGO** (VLDB’23) | Zhao et al. | VLDB | 2023 | A | MIPS→NN 变换、early termination；理论保证 | 相关工作或问题定义 |
| **BanditMIPS** (ICML’24) | Tiwari et al. | ICML | 2024 | A | 高维 MIPS、随机算法；偏理论/算法，与本文系统优化互补 | 可选；相关工作·MIPS 方法 |

### 3.3 RAG 与检索系统（与第一章、第二章背景相关）

| 文献 | 作者 | 会议/期刊 | 年份 | CCF | 与 DyLB-IVF 相关性 | 建议引用位置 |
|------|------|-----------|------|-----|--------------------|--------------|
| **PipeRAG** | (需核实 venue) | (需核实) | 2024 | — | 检索与生成流水线、延迟优化；若为 CCF-A/B 可作 RAG 系统背景 | 绪论/相关工作·RAG |
| **RankRAG** | (NeurIPS’24) | NeurIPS | 2024 | A | 检索与生成统一排序；偏端到端模型 | 可选；RAG 背景 |
| **Sparse RAG** (ICLR’25) | (需核实) | ICLR | 2025 | 多视为 A | 稀疏上下文选择、RAG 效率 | 若强调 RAG 场景可放相关工作 |

### 3.4 系统 / 并行 / 索引（与第四章、第五章相关）

| 文献 | 作者 | 会议/期刊 | 年份 | CCF | 与 DyLB-IVF 相关性 | 建议引用位置 |
|------|------|-----------|------|-----|--------------------|--------------|
| **HAKES** (VLDB’25) | (待核实) | VLDB | 2025 | A | 高吞吐向量库、两阶段 ANN；可对比“系统设计”与部署 | 可选；系统实现或相关工作 |
| **VSAG** (VLDB’25) | (Ant Group) | VLDB | 2025 | A | 图 ANN、内存与参数优化；与本文倒排+多线程形成不同路线 | 可选；相关工作·向量检索系统 |

---

## 四、评估结论与后续动作

### 4.1 优先建议新增（满足近三年 + CCF-A/B，且与本文直接相关）

1. **Mallia et al., SIGIR 2024 — Faster Learned Sparse Retrieval with Block-Max Pruning (PULSE)**  
   - **理由**：与 ref8（BMP’23）同系列，CCF-A，与本文块划分与剪枝可直接对比或区分。  
   - **动作**：核实标题与作者（Mallia, Suel, Tonellotto），确认 SIGIR 2024 正式出版信息后，可加入 ref.bib，在“剪枝与近似策略”或实验对比中引用。

2. **VLDB’23 / VLDB’25 中 MIPS 或向量检索工作（如 FARGO、PSP 等）**  
   - **理由**：CCF-A，与 Sparse-AMIPS 问题定义及“图 vs 倒排”对比相关。  
   - **动作**：任选 1 篇，核实作者与标题后加入；在“稀疏向量检索与 Sparse-AMIPS”或“倒排 vs 图索引”处引用。

### 4.2 可选新增（视篇幅与叙述需要）

- **ICML’24 BanditMIPS**：MIPS 理论/算法层面，与本文系统优化互补。  
- **NeurIPS’24 RankRAG / ICLR’25 Sparse RAG**：RAG 端到端或稀疏上下文，用于强化“RAG 中检索效率”的动机。  
- **VLDB’25 HAKES / VSAG**：向量/图检索系统，用于系统与部署层面的对比。

### 4.3 不纳入或需谨慎

- **仅 arXiv、无 CCF-A/B 会议/期刊版本的论文**：按您要求不作为参考或评估依据。  
- **非 2023–2025 的文献**：仅在有明确经典性需求时保留（如 Chase-Lev 已撤引，不再加回）。

### 4.4 后续操作顺序（仍不修改正文时）

1. 按上表逐篇核实：**完整标题、作者、会议/期刊、卷期页、年份**（以 DBLP 或官网为准）。  
2. 确认 **CCF 分级**（以当前 CCF 目录为准）。  
3. 确定要引用的 1–2 篇后，再在 `ref.bib` 中新增条目，并在正文中增加引用与 1–2 句表述。

---

*报告生成后仅作检索与评估使用；未对现有 ref1–ref12 及正文做任何修改。*
