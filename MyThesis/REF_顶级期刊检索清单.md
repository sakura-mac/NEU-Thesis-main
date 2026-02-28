# 近五年顶级期刊论文检索清单（2020–2025）

**说明**：以下为与“稀疏向量检索、MIPS、倒排索引、RAG、向量检索”相关的**顶级期刊**论文，供您决定是否插入及插入位置。期刊多为 CCF-A 或领域内公认顶刊。

**扩展检索**：已按更全关键词（稀疏向量、RAG、向量检索、倒排索引、MIPS、learned sparse、multi-vector 等）重新检索**会议+期刊**，完整清单见 **`REF_会议与期刊检索清单_扩展版.md`**（含 SIGIR/VLDB/NeurIPS/ICLR/ICML/KDD/ACL/WWW/ICDE 及 TOIS/JMLR 等，并标注已在 ref.bib 与候选新增）。

---

## 一、已核实出版信息的期刊论文

### 1. ACM Transactions on Information Systems (TOIS) — CCF-A

| 序号 | 标题 | 作者 | 年份 | 卷/期/页 | 与本文相关性 | 建议引用位置 |
|------|------|------|------|----------|--------------|--------------|
| **J1** | Bridging Dense and Sparse Maximum Inner Product Search | Sebastian Bruch, Franco Maria Nardini, Amir Ingber, Edo Liberty | 2024 | 42(6), 151:1–151:38 | 统一稠密/稀疏 MIPS、IVF 检索、与本文倒排路线可对比 | 相关工作·稀疏检索与 Sparse-AMIPS；或问题定义 |
| **J2** | Towards Effective and Efficient Sparse Neural Information Retrieval | Thibault Formal, Carlos Lassance, Benjamin Piwowarski, Stéphane Clinchant | 2024 | 42(5) | 稀疏神经 IR、SPLADE 系列、效率与效果；与本文稀疏检索与索引优化直接相关 | 相关工作·稀疏检索或·剪枝与近似 |

### 2. Journal of Machine Learning Research (JMLR) — CCF-A

| 序号 | 标题 | 作者 | 年份 | 卷/期/页 | 与本文相关性 | 建议引用位置 |
|------|------|------|------|----------|--------------|--------------|
| **J3** | Maximum Inner Product Search: From Practice to Theory | Wang et al. | 2018 | 19(1), 2535–2586 | **已在 ref10 中引用** | 保持现状 |
| **J4** | （其他 JMLR 检索相关：如 Anisotropic Vector Quantization 等多为会议延伸或不同主题，可选） | — | 2020+ | — | MIPS 量化等；与本文系统优化互补 | 可选；相关工作·MIPS 方法 |

### 3. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI) — CCF-A

| 序号 | 标题 | 作者 | 年份 | 与本文相关性 | 建议引用位置 |
|------|------|------|------|--------------|--------------|
| **J5** | Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs | Malkov, Yashunin | 2018 | **已在 ref3 中引用** | 保持现状 |
| **J6** | （TPAMI 近五年检索/ANN 多为图像或通用 ANN，与稀疏 MIPS 直接相关较少） | — | — | — | 若需“图索引/ANN”对比可泛引 | 可选 |

### 4. Transactions of the Association for Computational Linguistics (TACL) — CCF-A

| 序号 | 标题 | 作者 | 年份 | 与本文相关性 | 建议引用位置 |
|------|------|------|------|--------------|--------------|
| **J7** | Natural Questions: A Benchmark for Question Answering Research | Kwiatkowski et al. | 2019 | **已在 ref11 中引用** | 保持现状 |
| **J8** | （TACL 中 RAG/检索多为长文、对话、评估；与“检索引擎/索引结构”直接相关的需逐篇核实） | — | — | — | 可选 | 绪论/相关工作·RAG 背景 |

### 5. Proceedings of the VLDB Endowment (PVLDB，期刊式出版) — CCF-A

| 序号 | 标题 | 作者 | 年份 | 与本文相关性 | 建议引用位置 |
|------|------|------|------|--------------|--------------|
| **J9** | 已在 ref14、ref18、ref20、ref21、ref26 中引用多篇 VLDB/PVLDB 工作 | — | — | — | — |

---

## 二、建议优先考虑插入的期刊论文（未在 ref.bib 中）

| 编号 | 期刊 | 标题 | 作者 | 年份 | 一句话摘要 | 建议插入章节 |
|------|------|------|------|------|------------|--------------|
| **J1** | TOIS | Bridging Dense and Sparse Maximum Inner Product Search | Bruch, Nardini, Ingber, Liberty | 2024 | 统一稠密/稀疏 MIPS，研究 IVF 与聚类划分，与本文倒排+块划分形成对比 | 第 2 章·稀疏向量检索与 Sparse-AMIPS；或第 1 章背景 |
| **J2** | TOIS | Towards Effective and Efficient Sparse Neural Information Retrieval | Formal, Lassance, Piwowarski, Clinchant | 2024 | 稀疏神经 IR 综述与 SPLADE 系列效率/效果，与本文稀疏检索与剪枝紧密相关 | 第 2 章·稀疏检索或·剪枝与近似策略 |

---

## 三、其他期刊（可选，需进一步核实）

- **Information Processing & Management (IP&M)**：Elsevier，信息检索重要期刊；可检索 “sparse retrieval”“learned sparse” 近五年。
- **Information Retrieval Journal (Springer)**：可检索 SPLADE、稀疏检索、两阶段检索等。
- **ACM Computing Surveys**：综述类；若有“检索方法”“RAG”等近五年综述，可作背景引用。
- **JAIR**：检索相关论文相对分散，可按需检索 “retrieval”“nearest neighbor” 等。

---

## 四、BibTeX 草稿（供您决定插入后使用）

### J1 — TOIS 2024, Bruch et al.

```bibtex
@article{ref_TOIS_Bruch24,
  author  = {Bruch, S. and Nardini, F. M. and Ingber, A. and Liberty, E.},
  title   = {Bridging Dense and Sparse Maximum Inner Product Search},
  journal = {ACM Transactions on Information Systems},
  year    = {2024},
  volume  = {42},
  number  = {6},
  pages   = {151:1--151:38}
}
```

### J2 — TOIS 2024, Formal et al.

```bibtex
@article{ref_TOIS_Formal24,
  author  = {Formal, T. and Lassance, C. and Piwowarski, B. and Clinchant, S.},
  title   = {Towards Effective and Efficient Sparse Neural Information Retrieval},
  journal = {ACM Transactions on Information Systems},
  year    = {2024},
  volume  = {42},
  number  = {5}
}
```

---

## 五、您可做的选择

1. **仅插入 J1**：在“稀疏向量检索与 Sparse-AMIPS”或“问题定义”处增加对稠密/稀疏 MIPS 统一框架与 IVF 的对比。
2. **仅插入 J2**：在“稀疏检索”或“剪枝与近似策略”处增加对稀疏神经 IR 与 SPLADE 系列效率/效果的综述性引用。
3. **同时插入 J1 + J2**：在第二章不同小节分别引用，突出“MIPS 统一视角”与“稀疏神经 IR 效率”两条线。
4. **暂不插入**：保留本清单，后续若需要“期刊权重”或审稿人要求再补。

您确定要插入的编号（J1 / J2 / 两者）及希望插入的章节/小节后，我可以按您的选择修改 `ref.bib` 和正文并给出具体表述建议。
