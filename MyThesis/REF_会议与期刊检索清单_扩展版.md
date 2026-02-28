# 会议与期刊检索清单（扩展关键词）

**检索关键词**：稀疏向量、sparse vector、RAG、检索增强生成、向量检索、vector retrieval、倒排索引、inverted index、MIPS、learned sparse、multi-vector、dense retrieval、近似最近邻、ANN、SPLADE、ColBERT  
**范围**：近五年（2020–2025），CCF-A/B 或领域顶会顶刊。  
**说明**：下表区分「已在 ref.bib」与「候选新增」，便于您决定插入与否及插入位置。

---

## 一、会议论文（按会议/年份）

### 1. SIGIR（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | SPLADE: Sparse Lexical and Expansion Model for First Stage Ranking | Formal, Piwowarski, Clinchant | 2021 | 稀疏表示与首阶段排序 | **ref1** |
| — | SOSIA: Efficient Approximate NN Search for Sparse Vectors with Min-Hash | Teofili, Macdonald, Ounis | 2022 | 稀疏向量近似检索、Min-Hash | **ref9** |
| — | Representation Sparsification with Hybrid Thresholding for Fast SPLADE | Qiao, Yang, He, Yang | 2023 | SPLADE 稀疏化与加速 | **ref24** |
| — | Fast Learned Sparse Retrieval with Block-Max Pruning | Carlson, Xie, Yang | 2023 | 学习稀疏+块最大剪枝 | **ref8** |
| — | Efficient Inverted Indexes for Approximate Retrieval over Learned Sparse Representations (Seismic) | Bruch, Nardini, Rulli, Venturini | 2024 | 学习稀疏+倒排索引、几何分块 | **ref7** |
| — | Faster Learned Sparse Retrieval with Block-Max Pruning | Mallia, Suel, Tonellotto | 2024 | 块最大剪枝、动态剪枝 | **ref13** |
| — | Scaling Laws for Dense Retrieval | Yan, Zhan, Ai, Mao, Su, Chen, Liu | 2024 | 稠密检索规模律 | **ref23** |
| **C1** | SLIM: Sparsified Late Interaction for Multi-Vector Retrieval with Inverted Indexes | Li, Lin, Ma, Lin (Waterloo) | 2023 | 多向量→稀疏词表、倒排、与 ColBERT 对比 | 候选 |
| **C2** | Stochastic RAG: End-to-End RAG through Expected Utility Maximization | Zamani, Bendersky | 2024 | 可微检索、RAG 端到端优化 | 候选 |
| **C3** | RAGentA: Multi-Agent RAG for Attributed QA | Besrour, He, Schreieder, Färber | 2025 | RAG+多智能体、稀疏+稠密混合检索 | 候选 |

### 2. VLDB / PVLDB（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | FARGO: Fast MIPS via Global Multi-Probing | Zhao, Zheng, Yi, Luan, Xie, Zhou, Jensen | 2023 | MIPS、全局多探测 | **ref14** |
| — | Maximum Inner Product is Query-Scaled Nearest Neighbor (PSP) | Chen, Fu, Wang, Ke, Gao, Zhou, Ni, Zeng | 2025 | MIPS 与 NN 关系、查询缩放 | **ref18** |
| — | HAKES: Scalable Vector Database for Embedding Search | Hu, Cai, Dinh, Xie, Yue, Chen, Ooi | 2025 | 向量库、嵌入检索 | **ref20** |
| — | VSAG: Optimized Search Framework for Graph-based ANN | Zhong et al. | 2025 | 图 ANN、向量检索框架 | **ref21** |
| — | Cracking Vector Search Indexes (CrackIVF) | Mageirakos, Wu, Alonso | 2025 | 自适应分区、RAG 索引 | **ref26** |
| **C4** | Chameleon: Heterogeneous Accelerator for RALMs | Jiang et al. (ETH) | 2025 | RAG 硬件、FPGA 向量检索 | 候选 |

### 3. NeurIPS（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | Retrieval-Augmented Generation for Knowledge-Intensive NLP | Lewis et al. | 2020 | RAG 奠基 | **ref2** |
| — | RankRAG: Unifying Context Ranking with RAG in LLMs | Yu, Ping, Liu, Wang, You, Zhang, Shoeybi, Catanzaro | 2024 | RAG 与上下文排序 | **ref17** |
| — | xRAG: Extreme Context Compression for RAG with One Token | Cheng, Wang, Zhang, Ge, Chen, Wei, Zhang, Zhao | 2024 | RAG 上下文压缩 | **ref22** |
| **C5** | XTR: Rethinking the Role of Token Retrieval in Multi-Vector Retrieval | Lee, Dai, Duddu, Lei, Naim, Chang, Zhao (DeepMind) | 2023 | 多向量/ColBERT、token 检索与打分 | 候选 |
| **C6** | MUVERA: Multi-Vector Retrieval via Fixed Dimensional Encoding | Jayaram, Dhulipala, Hadian, Lee, Mirrokni | 2024 | 多向量→单向量编码、FDE | 候选 |
| **C7** | LoRANN: Low-Rank Matrix Factorization for ANN Search | Jääsaari, Hyvönen, Roos | 2024 | 聚类 ANN、低秩、与 IVF 思路可对比 | 候选 |

### 4. ICLR（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | Self-RAG: Learning to Retrieve, Generate, and Critique | Asai, Wu, Wang, Sil, Hajishirzi | 2024 | RAG 自反思与检索 | **ref25** |
| — | Accelerating Inference of RAG via Sparse Context Selection | Zhu, Gu, Sikora, Ko, Liu, Lin, Shu, Luo, Meng, Liu, Chen | 2025 | RAG 推理、稀疏上下文选择 | **ref19** |
| **C8** | （其他 ICLR 稀疏/多向量检索可按需补充） | — | 2024–2025 | — | 可选 |

### 5. ICML（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | Faster Maximum Inner Product Search in High Dimensions (BanditMIPS) | Tiwari, Kang, Lee, Lee, Piech, Thrun, Shomorony, Zhang | 2024 | 高维 MIPS、随机算法 | **ref15** |
| **C9** | （ICML 其他 MIPS/ANN 如 SOAR、KDindex 等可按需补） | — | 2023–2024 | MIPS/ANN 索引 | 可选 |

### 6. KDD（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | PipeRAG: Fast RAG via Adaptive Pipeline Parallelism | Jiang, Zhang, Han, Wang, Wang, Kraska | 2025 | RAG 流水线、检索与生成并行 | **ref16** |

### 7. ACL / EMNLP / WWW（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| **C10** | CITADEL: Conditional Token Interaction via Dynamic Lexical Routing for Multi-Vector Retrieval | Li, Lin, Oguz, Ghoshal, Lin, Mehdad, Yih, Chen | 2023 | 多向量、动态词表路由、约 40× 加速 | 候选 |
| **C11** | OneSparse: A Unified System for Multi-index Vector Search | Chen, Zheng, Chen, Xu, Zhang, Wu, Han, Yuan, Li, Wang, Li, Yang, Sun, Deng, Sun, Zhang, Yang (Microsoft) | 2024 | 多索引向量检索、稀疏+稠密统一、Bing 落地 | 候选 |

### 8. 其他会议（ICDE, CIKM, WSDM 等）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| **C12** | SOSIA: Efficient Approximate MIPS over Sparse Vectors (SOS+MinHash) | Zhao, Chen, Huang, Zhang, Zheng, Zhou | 2024 (ICDE) | 稀疏 MIPS、SOS 变换、MinHash（与 ref9 不同工作） | 候选 |

---

## 二、期刊论文（按期刊）

### 1. ACM TOIS（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| **J1** | Bridging Dense and Sparse Maximum Inner Product Search | Bruch, Nardini, Ingber, Liberty | 2024 | 稠密/稀疏 MIPS 统一、IVF 检索 | 候选（见原期刊清单） |
| **J2** | Towards Effective and Efficient Sparse Neural Information Retrieval | Formal, Lassance, Piwowarski, Clinchant | 2024 | 稀疏神经 IR、SPLADE 系列、效率与效果 | 候选（见原期刊清单） |

### 2. JMLR / TPAMI / TACL（CCF-A）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| — | Maximum Inner Product Search: From Practice to Theory | Wang et al. | 2018 | MIPS 理论与实践 | **ref10** |
| — | HNSW: Efficient and Robust ANN Using Hierarchical NSW Graphs | Malkov, Yashunin | 2018 | 图 ANN | **ref3** |
| — | Natural Questions: A Benchmark for QA Research | Kwiatkowski et al. | 2019 | QA 基准 | **ref11** |

### 3. PVLDB（期刊式出版，CCF-A）

已在 ref.bib 的 VLDB 系工作：ref14（FARGO）、ref18（PSP）、ref20（HAKES）、ref21（VSAG）、ref26（CrackIVF）。候选见上文 VLDB 会议表 **C4**。

### 4. 其他期刊（IP&M、Information Retrieval Journal、ACM Computing Surveys 等）

| 编号 | 标题 | 作者 | 年份 | 与本文相关性 | 状态 |
|------|------|------|------|--------------|------|
| **J3** | （IP&M / IRJ 中 “sparse retrieval”“learned sparse” 近五年可再检索） | — | 2022–2025 | 稀疏检索、学习稀疏 | 可选 |

---

## 三、按主题分类（便于插入正文）

- **稀疏向量 / 学习稀疏 / 倒排索引**：ref1, ref7, ref8, ref9, ref13, ref24；候选 C1, J1, J2, C12。  
- **MIPS / 高维内积检索**：ref10, ref14, ref15, ref18；候选 J1, C12。  
- **RAG / 检索增强生成**：ref2, ref4, ref16, ref17, ref19, ref22, ref25；候选 C2, C3, C4。  
- **多向量 / ColBERT 类**：候选 C5, C6, C10, C11。  
- **向量检索 / ANN / 图索引**：ref3, ref20, ref21, ref26；候选 C7, C4。  

---

## 四、候选新增汇总（未在 ref.bib 中）

| 类型 | 编号 | 标题 |  venue | 一句话与 DyLB-IVF 的对比/关联 |
|------|------|------|--------|-------------------------------|
| 会议 | C1 | SLIM: Sparsified Late Interaction with Inverted Indexes | SIGIR 2023 | 多向量→稀疏+倒排，可与本文“稀疏倒排+块划分”对比 |
| 会议 | C2 | Stochastic RAG | SIGIR 2024 | RAG 端到端可微检索，可与本文“检索层优化”区分 |
| 会议 | C3 | RAGentA | SIGIR 2025 | RAG 多智能体+稀疏/稠密混合，应用层 |
| 会议 | C4 | Chameleon | VLDB 2025 | RAG 硬件加速，与本文软件侧索引/并行互补 |
| 会议 | C5 | XTR: Token Retrieval in Multi-Vector Retrieval | NeurIPS 2023 | 多向量 token 检索与打分，与本文单向量稀疏 MIPS 不同路线 |
| 会议 | C6 | MUVERA: Multi-Vector via Fixed Dim Encoding | NeurIPS 2024 | 多向量压成单向量，与本文稀疏倒排路线可对比 |
| 会议 | C7 | LoRANN: Low-Rank for ANN | NeurIPS 2024 | 聚类 ANN+低秩，与本文 IVF+块划分可对比 |
| 会议 | C10 | CITADEL: Dynamic Lexical Routing | ACL 2023 | 多向量动态词表路由，与本文稀疏块划分不同 |
| 会议 | C11 | OneSparse: Multi-index Vector Search | WWW 2024 | 多索引统一引擎、工业落地，可与本文系统层面对比 |
| 会议 | C12 | SOSIA: Approximate MIPS over Sparse (ICDE) | ICDE 2024 | 稀疏 MIPS、SOS+MinHash，与 ref9（SIGIR 2022）不同 |
| 期刊 | J1 | Bridging Dense and Sparse MIPS (TOIS) | TOIS 2024 | 统一稠密/稀疏 MIPS、IVF，与本文倒排+块划分对比 |
| 期刊 | J2 | Effective and Efficient Sparse Neural IR (TOIS) | TOIS 2024 | 稀疏神经 IR 与 SPLADE 效率，与本文剪枝/近似可衔接 |

---

## 五、使用建议

1. **优先考虑插入**：J1、J2（期刊权重高，与稀疏/MIPS/倒排直接相关）；C1（SLIM）、C5（XTR）、C6（MUVERA）用于多向量/稀疏检索对比；C2（Stochastic RAG）用于 RAG 相关工作。  
2. **按需插入**：C3、C4、C7、C10、C11、C12，根据章节篇幅与审稿意见再补。  
3. **插入位置建议**（与现有正文对应）：  
   - 第 2 章 相关工作：稀疏检索与 Sparse-AMIPS → J1, J2, C1, C12；RAG 与检索层 → C2, C3；多向量检索 → C5, C6, C10, C11；向量/图索引 → C7, C4。  
   - 第 1 章 背景与问题：MIPS/向量检索背景 → J1；RAG 应用 → C2, C3。  

您确定要插入的编号（如 J1+J2+C1+C2+C5）及希望出现的章节/小节后，我可以按您的选择修改 `ref.bib` 和正文并给出具体表述建议。
