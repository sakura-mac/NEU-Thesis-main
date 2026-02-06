# TexTemplate 使用说明

这个文件夹是“论文正文模板”，不影响原始 `Tex/` 目录内容。

## 用法一：直接替换正文入口
1. 打开 `Tex/Mainmatter.tex`
2. 将 `\input{Tex/Chap_*.tex}` 替换为：
   ```
   \input{TexTemplate/Chap_1_Intro.tex}
   \input{TexTemplate/Chap_2_Related.tex}
   \input{TexTemplate/Chap_3_Method.tex}
   \input{TexTemplate/Chap_4_Experiment.tex}
   \input{TexTemplate/Chap_5_Conclusion.tex}
   ```

## 用法二：复制到 Tex/ 目录再写
1. 把 `TexTemplate/Chap_*.tex` 复制到 `Tex/`
2. 在 `Tex/Mainmatter.tex` 改为 `\input{Tex/Chap_*.tex}`

你可以直接在模板文件中替换标题和正文内容。
