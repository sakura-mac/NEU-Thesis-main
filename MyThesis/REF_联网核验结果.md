# DyLB-IVF 引用联网核验结果

**核验范围**：`MyThesis/Biblio/ref.bib` 中 `ref1` 至 `ref81` 全部条目。  
**核验方式**：逐条使用网络检索核对题名、作者、年份、会议/期刊；优先采用官方 proceedings、ACL Anthology、PMLR、PVLDB、IEEE Xplore、ACM DL、Springer、JMLR、arXiv 等权威来源。  
**处理原则**：

- 能与正式论文或真实预印本一一对应的条目：保留。
- 存在真实论文但题名写法不精确的条目：修正元数据。
- 题名/出处无法与真实论文稳定对应的条目：从正文移除依赖，并从 `ref.bib` 删除。

## 结论

- **联网核验通过并保留**：74 条
- **联网核验通过但修正元数据**：2 条
- **联网未能坐实，已从正文和 `ref.bib` 清理**：7 条
- **当前编译后的参考文献条目数**：74 条

## 逐条结果

| Key | 状态 | 结果 |
|---|---|---|
| ref1 | 通过 | SIGIR 2021 SPLADE，已核验 |
| ref2 | 通过 | NeurIPS 2020 RAG，已核验 |
| ref3 | 通过 | TPAMI 2020 HNSW，已核验 |
| ref4 | 删除 | 未找到与 `Natural Language Processing 2025` 完整对应的权威正式发表记录 |
| ref5 | 通过 | ASPLOS 2025，已核验 |
| ref6 | 通过 | ICTIR 2025，已核验 |
| ref7 | 通过 | SIGIR 2024 SEISMIC，已核验 |
| ref8 | 通过 | SIGIR 2022 SPLADE efficiency study，已核验 |
| ref9 | 通过 | ICDE 2024 SOSIA，已核验 |
| ref10 | 通过 | NeurIPS 2014 ALSH，已核验 |
| ref11 | 通过 | TACL 2019 Natural Questions，已核验 |
| ref12 | 通过 | CoCo@NIPS 2016 MS MARCO，已核验 |
| ref13 | 通过 | SIGIR 2024 BMP，已核验 |
| ref14 | 通过 | PVLDB 2023 FARGO，已核验 |
| ref15 | 通过 | ICML 2024 BanditMIPS，已核验 |
| ref16 | 通过 | KDD 2025 PipeRAG，已核验 |
| ref17 | 通过 | NeurIPS 2024 RankRAG，已核验 |
| ref18 | 通过 | PVLDB 2025 PSP，已核验 |
| ref19 | 通过 | ICLR 2025 Sparse RAG，已核验 |
| ref20 | 通过 | PVLDB 2025 HAKES，已核验 |
| ref21 | 通过 | PVLDB 2025 VSAG，已核验 |
| ref22 | 通过 | NeurIPS 2024 xRAG，已核验 |
| ref23 | 通过 | SIGIR 2024 Scaling Laws for Dense Retrieval，已核验 |
| ref24 | 通过 | SIGIR 2023 hybrid thresholding for SPLADE，已核验 |
| ref25 | 通过 | ICLR 2024 Self-RAG，已核验 |
| ref26 | 通过 | PVLDB 2025 CrackIVF / Cracking Vector Search Indexes，已核验 |
| ref27 | 通过 | TOIS 2024 dense/sparse MIPS unified view，已核验 |
| ref28 | 通过 | TOIS 2024 sparse neural IR survey，已核验 |
| ref29 | 通过 | SIGIR 2023 SLIM，已核验 |
| ref30 | 通过 | SIGIR 2024 Stochastic RAG，已核验 |
| ref31 | 通过 | NeurIPS 2023 XTR，已核验 |
| ref32 | 通过 | NeurIPS 2024 MUVERA，已核验 |
| ref33 | 通过 | ACL 2023 CITADEL，已核验 |
| ref34 | 通过 | WWW 2024 OneSparse，已核验 |
| ref35 | 通过 | EMNLP 2020 DPR，已核验 |
| ref36 | 通过 | SIGIR 2020 ColBERT，已核验 |
| ref37 | 通过 | NeurIPS 2021 BEIR，已核验 |
| ref38 | 通过 | ICLR 2021 ANCE，已核验 |
| ref39 | 通过 | FnTIR 2009 BM25 and Beyond，已核验 |
| ref40 | 通过 | TPAMI 2011 PQ，已核验 |
| ref41 | 通过 | SPAA 2005 Chase-Lev deque，已核验 |
| ref42 | 通过 | IIR 教材，已核验 |
| ref43 | 通过 | SIGIR 2021 DeepImpact，已核验 |
| ref44 | 通过 | arXiv:2312.10997 RAG survey，已核验 |
| ref45 | 通过 | SIGIR 2022 RankFlow，已核验 |
| ref46 | 通过 | NAACL 2021 COIL，已核验 |
| ref47 | 通过 | SIGIR 2022 MS MARCO V1/V2 expansions，已核验 |
| ref48 | 通过 | IEEE TBD 2021 Faiss GPU paper，已核验 |
| ref49 | 通过 | TACL 2023 MIRACL，已核验 |
| ref50 | 通过 | ICML 2022 unsupervised dense IR，已核验 |
| ref51 | 通过 | arXiv 2019 BERT reranking，已核验 |
| ref52 | 通过 | NeuIR 2019 DocTTTTTQuery，已核验 |
| ref53 | 通过 | CIKM 2021 JPQ，已核验 |
| ref54 | 删除 | `arXiv:2402.10955` 与题名未能稳定对应，已移除 |
| ref55 | 通过 | ICML 2020 REALM，已核验 |
| ref56 | 通过 | arXiv 2023 REPLUG，已核验 |
| ref57 | 通过 | JMLR 2023 Atlas，已核验 |
| ref58 | 通过 | TACL 2021 sparse/dense/attentional retrieval，已核验 |
| ref59 | 通过 | IR Journal 2018 neural IR survey，已核验 |
| ref60 | 删除 | 未找到与 `ACM Computing Surveys 2024` 和该题名一一对应的正式条目 |
| ref61 | 通过 | SIGIR 2022 SPLADE v2，已核验 |
| ref62 | 通过 | SIGIR 2021 hard negatives，已核验 |
| ref63 | 通过 | SIGIR 2021 TAS-Balanced，已核验 |
| ref64 | 修正 | 题名改为 `Comparing Score Aggregation Approaches for Document Retrieval with Pretrained Transformers` |
| ref65 | 通过 | WSDM 2020 Capreolus，已核验 |
| ref66 | 通过 | SIGIR Forum / arXiv conceptual framework，已核验 |
| ref67 | 通过 | CIKM 2004 BM25F，已核验 |
| ref68 | 通过 | EMNLP 2021 Condenser，已核验 |
| ref69 | 通过 | NAACL 2022 ColBERTv2，已核验 |
| ref70 | 通过 | SOSP 2023 PagedAttention，已核验 |
| ref71 | 通过 | SPE 2015 SIMD decoding，已核验 |
| ref72 | 通过 | PPoPP 2013 weak memory work-stealing，已核验 |
| ref73 | 删除 | 未找到与该题名和 ACL 2022 一一对应的正式论文 |
| ref74 | 通过 | ACL 2023 SimLM，已核验 |
| ref75 | 删除 | 未找到与该题名和 EMNLP 2023 一一对应的正式论文 |
| ref76 | 修正 | 题名改为 `Self-Instruct: Aligning Language Models with Self-Generated Instructions` |
| ref77 | 通过 | EMNLP 2022 UPR，已核验 |
| ref78 | 通过 | ICML 2022 RETRO，已核验 |
| ref79 | 删除 | 未找到与该题名和 SIGIR 2022 一一对应的正式论文 |
| ref80 | 删除 | 检索结果指向 SIGIR 2021 `Optimizing Dense Retrieval Model Training with Hard Negatives`，与原条目不符 |
| ref81 | 通过 | JACM 1999 work stealing，已核验 |

## 已落实到正文的修改

- 删除正文对 `ref4`、`ref54`、`ref60`、`ref73`、`ref75`、`ref79`、`ref80` 的依赖。
- 用已联网核验通过的文献重写对应表述：
  - RAG 综述处统一保留 `ref44`
  - MIPS/稀疏不均衡处改为 `ref10` + `ref27`
  - 稠密检索训练方法处保留 `ref62`
  - 上下文利用处改为 `ref19`、`ref22`、`ref77`
  - 排序相关处改为 `ref45`
- 在第五章补加了 `ref7` 与 `ref16`，明确 DyLB-IVF 与检索引擎层/流水线层工作的互补定位。

## 备注

- 本次“真实性核验”的标准是：**能否在线稳定找到与 bib 条目一致的真实论文记录**，而不是仅能找到主题相近的博客、聚合页或二手转述。
- 对于 arXiv 条目，只要 arXiv 编号与题名、作者能够稳定对应，也视为真实可引用条目。
