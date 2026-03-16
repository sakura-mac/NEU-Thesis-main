# 论文项目说明（面向 AI）

本文件夹是**单篇学位论文**的完整内容与结构。**用户会提供论文内容（题目、摘要、各章要点或全文等），你的任务是根据这些信息填写/生成本文件夹内的对应文件，使论文能正确编译并输出 PDF。**

---

## 一、目录与文件职责

本文件夹**自包含**，可整体复制或移出到任意位置独立使用，不依赖上级目录。

```
本文件夹/
├── build.py            # 在本文件夹内执行即可编译
├── Thesis.tex          # 主入口，勿改 \input 路径与编译顺序
├── Frontpages.tex       # 封面：标题、作者、导师、专业、学院、日期等
├── Abstract.tex         # 中文摘要 + 英文摘要 + \keywords / \englishkeywords
├── Mainmatter.tex       # 仅负责按顺序 \input 各章，增删章时改此处与对应 Chap_*.tex
├── Backmatter.tex       # 致谢、攻读学位期间成果
├── Chap_Intro.tex       # 第 1 章 绪论（背景、意义、本文工作与结构）
├── Chap_Related.tex     # 第 2 章 相关工作 / 文献综述
├── Chap_Method.tex      # 第 3 章 方法 / 技术方案
├── Chap_Experiment.tex  # 第 4 章 实验（设置、结果、分析）
├── Chap_Conclusion.tex  # 第 5 章 结论与展望
├── Appendix.tex         # 可选附录（需时在 Thesis.tex 的 backmatter 前增加 \input{Appendix}）
├── Style/               # 文档类与宏包（neuthesis、artratex、artracom 等），勿删
├── Img/neu/             # 封面用校徽与标题图（neu_logo.jpg、neu_title.jpg 等），勿删
└── Biblio/
    ├── ref.bib          # BibTeX 文献库，正文用 \cite{key} 引用
    └── gbt7714-unsrt.bst # 国标参考文献样式，勿改
```

- **路径约定**：所有 `\input`、`\bibliography` 均相对**本文件夹**；编译时工作目录即本文件夹。

---

## 二、根据用户提供的“论文内容”应填写/生成什么

| 用户提供的信息       | 你应填写/生成的文件与位置 |
|----------------------|----------------------------|
| 论文题目（中英文）   | `Frontpages.tex`：`\title`、`\chinesetitle`、`\englishtitle` |
| 作者、导师、学号等   | `Frontpages.tex`：`\author`、`\advisor`、`\authorno` 等 |
| 专业、学院、学位类型 | `Frontpages.tex`：`\major`、`\institute`、`\degree`、`\degreetype` 及英文对应项 |
| 日期（提交/答辩/授予） | `Frontpages.tex`：`\chinesedate`、`\submissiondate`、`\oraldefencedate`、`\degreedate`、`\englishdate` |
| 中文摘要与关键词     | `Abstract.tex`：中文摘要段落 + `\keywords{...}` |
| 英文摘要与关键词     | `Abstract.tex`：英文摘要段落 + `\englishkeywords{...}` |
| 绪论（背景、意义、结构） | `Chap_Intro.tex`：用 `\chapter`、`\section`、`\subsection` 组织 |
| 相关工作/文献综述   | `Chap_Related.tex`，引用写入 `Biblio/ref.bib`，正文用 `\cite{key}` |
| 方法/技术方案       | `Chap_Method.tex` |
| 实验设置与结果      | `Chap_Experiment.tex`（图表用 LaTeX 常用环境） |
| 结论与展望          | `Chap_Conclusion.tex` |
| 致谢、成果列表      | `Backmatter.tex` |
| 参考文献条目        | `Biblio/ref.bib`，格式遵循 BibTeX；正文中出现的引用均需在 ref.bib 中有对应 key |

- 若用户给出的章节与当前 5 章不一致（例如多出“系统实现”一章），则：在 `Mainmatter.tex` 中增加一行 `\input{Chap_XXX}`，并新建 `Chap_XXX.tex`，再按用户内容填写。
- 若用户未提供某一部分（如致谢），可保留占位或简短默认表述，不删掉已有结构。

---

## 三、编译与输出

- **工作目录**：本文件夹（即进入本文件夹后执行命令）。
- **命令**：在本文件夹内执行  
  `python build.py`  
  即可。无需依赖上级目录或仓库根。
- **输出**：PDF 与辅助文件生成在本文件夹下的 `Tmp/`，论文 PDF 为 `Tmp/Thesis.pdf`。

编译流程为：xelatex → bibtex（或 biber）→ xelatex × 2。参考文献未配置或暂无引用时，保留 `\bibliography{Biblio/ref}` 即可，ref.bib 可为空或仅含示例条目。

---

## 四、小结：你需要做的事

1. **读取用户提供的论文内容**（题目、摘要、各章内容、参考文献等）。
2. **按上表对应关系**，把内容填入本文件夹的 `Frontpages.tex`、`Abstract.tex`、`Chap_*.tex`、`Backmatter.tex` 以及 `Biblio/ref.bib`。
3. **保持**：`Thesis.tex` 的 `\input` 顺序与路径不变；`Mainmatter.tex` 中 `\input` 与现有章文件一致（若增删章则同步修改 `Mainmatter.tex` 和对应 `Chap_*.tex`）；`Biblio/` 下保留 `gbt7714-unsrt.bst`。
4. **提示用户**在本文件夹内执行 `python build.py`，完成后查看 `Tmp/Thesis.pdf`。

按此说明，**只要用户给出论文内容，即可在本文件夹内正确生成完整论文并编译通过。**
