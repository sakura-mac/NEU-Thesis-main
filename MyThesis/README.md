# MyThesis 使用说明

该文件夹包含基于 `main.tex` 主题整理的中文论文正文草稿，
不会影响原始 `Tex/` 目录内容。

## 切换到 MyThesis 正文
在 `Tex/Mainmatter.tex` 中将原有的 `\input{Tex/Chap_*.tex}` 替换为：
```
\input{MyThesis/Chap_Intro.tex}
\input{MyThesis/Chap_Related.tex}
\input{MyThesis/Chap_Method.tex}
\input{MyThesis/Chap_Experiment.tex}
\input{MyThesis/Chap_Conclusion.tex}
```

## 文件说明
- `MyThesis/Chap_Intro.tex`：绪论与问题定义
- `MyThesis/Chap_Related.tex`：相关工作
- `MyThesis/Chap_Method.tex`：系统设计与关键方法
- `MyThesis/Chap_Experiment.tex`：实验设置与结果分析
- `MyThesis/Chap_Conclusion.tex`：结论与展望
- `MyThesis/Mainmatter.tex`：供整体引用的入口文件
