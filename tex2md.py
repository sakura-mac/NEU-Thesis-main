#!/usr/bin/env python3
r"""将论文 TeX 源文件合并并转换为审阅用 Markdown 文档。

用法:
  python tex2md.py [--output 论文审阅.md]
  python tex2md.py -o docs/review.md

按 Thesis.tex / Mainmatter.tex 的 input 顺序拼接正文章节，并做 LaTeX -> MD 的简化转换，
便于在 Markdown 环境下审阅结构与文字。图表仅保留题注，公式与引用保留为可读形式。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MYTHESIS = ROOT / "MyThesis"
# 默认输出到上一级目录（与论文项目并列）
DEFAULT_OUTPUT = ROOT.parent / "论文审阅.md"

# 正文章节顺序（与 Mainmatter.tex 一致）
CHAPTERS = [
    "Chap_Intro.tex",
    "Chap_Related.tex",
    "Chap_SingleOpt.tex",
    "Chap_ParallelOpt.tex",
    "Chap_Implementation.tex",
    "Chap_Experiment.tex",
    "Chap_Conclusion.tex",
]

# 前置与后置
FRONT_TEX = ["Frontpages.tex", "Abstract.tex"]
BACK_TEX = ["Backmatter.tex"]


def read_tex(path: Path) -> str:
    r"""读取 .tex 文件并展开 \input{...}（仅展开 MyThesis 下的相对路径）。"""
    if not path.exists():
        return f"\n\n[未找到: {path}]\n\n"
    raw = path.read_text(encoding="utf-8", errors="replace")

    def expand_input(m: re.Match) -> str:
        rel = m.group(1).strip()
        if rel.startswith("MyThesis/"):
            rel = rel.replace("MyThesis/", "")
        else:
            rel = path.parent.name + "/" + rel if path.parent.name == "MyThesis" else rel
        sub = MYTHESIS / Path(rel).name
        return read_tex(sub)

    raw = re.sub(r"\\input\s*\{([^}]+)\}", expand_input, raw)
    return raw


def strip_comments(text: str) -> str:
    r"""去掉 LaTeX 注释（行首 % 与行内 %，但保留 \%）。"""
    lines = []
    for line in text.split("\n"):
        # 行首注释整行去掉
        s = line.strip()
        if s.startswith("%"):
            lines.append("")
            continue
        # 行内：把不在 \ 后面的 % 视为注释开始（简单处理：只去掉 \% 再按 % 切）
        out = []
        i = 0
        while i < len(line):
            if line[i : i + 2] == "\\%":
                out.append("%")
                i += 2
                continue
            if line[i] == "%":
                break
            out.append(line[i])
            i += 1
        lines.append("".join(out).rstrip())
    return "\n".join(lines)


def extract_figure(m: re.Match) -> str:
    """将 figure 环境替换为「图题 + [图]」."""
    body = m.group(0)
    cap = re.search(r"\\caption\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", body, re.DOTALL)
    label = re.search(r"\\label\s*\{([^}]+)\}", body)
    caption = cap.group(1).strip() if cap else "（无题注）"
    caption = clean_brace_text(caption)
    ref = f" (\\label{{{label.group(1)}}})" if label else ""
    return f"\n\n**图**{ref} {caption}\n\n[图]\n\n"


def extract_table(m: re.Match) -> str:
    """将 table 环境替换为「表题 + [表]」."""
    body = m.group(0)
    cap = re.search(r"\\caption\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", body, re.DOTALL)
    label = re.search(r"\\label\s*\{([^}]+)\}", body)
    caption = cap.group(1).strip() if cap else "（无题注）"
    caption = clean_brace_text(caption)
    ref = f" (\\label{{{label.group(1)}}})" if label else ""
    return f"\n\n**表**{ref} {caption}\n\n[表]\n\n"


def clean_brace_text(s: str) -> str:
    """简单去掉一层 {} 与常见 LaTeX 命令，保留内容。"""
    s = re.sub(r"\\quad\s*", " ", s)
    s = re.sub(r"\\label\s*\{[^}]*\}", "", s)
    s = re.sub(r"\\ref\s*\{([^}]+)\}", r"[\1]", s)
    s = re.sub(r"\\textbf\s*\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textit\s*\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\texttt\s*\{([^}]*)\}", r"`\1`", s)
    s = re.sub(r"\\emph\s*\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\\$", "$", s)
    return s


def strip_simple_commands(text: str) -> str:
    """去掉仅含单参数的命令，保留括号内文字（用于封面/摘要中的 \\title、\\keywords 等）。"""
    # 保留内容的命令（输出为「键: 值」或仅值）
    keep_content = (
        "title", "chinesetitle", "author", "advisor", "degree", "major", "keywords",
        "englishkeywords", "chaptermark", "englishtitle", "englishauthor",
    )
    # 只删不保留的命令
    drop_only = (
        "category", "confidential", "UDC", "schoollogo", "advisorsec", "institute",
        "research", "authorno", "chinesedate", "submissiondate", "oraldefencedate",
        "degreedate", "chairman", "reviewer", "degreetype", "englishadvisor",
        "englishdegree", "englishdegreetype", "englishthesistype", "englishuniversity",
        "englishmajor", "englishinstitute", "englishdate", "makereviewcover",
        "makeprintcover", "makechinesetitle", "makeenglishtitle", "makedeclaration",
    )
    # 先处理长命令名，避免 \englishdegree 误删 \englishdegreetype 导致残留 \type{...}
    for cmd in sorted(drop_only, key=len, reverse=True):
        text = re.sub(rf"\\{re.escape(cmd)}\s*\{{[^}}]*\}}\s*", "", text)
        text = re.sub(rf"\\{re.escape(cmd)}\s*", "", text)
    for cmd in keep_content:
        # \command{...} -> 内容（只保留一层括号内）
        text = re.sub(rf"\\{re.escape(cmd)}\s*\{{([^{{}}]*)\}}\s*", r"\1\n", text)
    return text


def latex_to_md(text: str) -> str:
    """LaTeX 转 Markdown（审阅用，保留结构与可读性）。"""
    # 去掉注释
    text = strip_comments(text)
    # 去掉封面/摘要中的简单命令
    text = strip_simple_commands(text)

    # 去掉 \begin{document} 等文档级命令之间的噪音（可选）
    text = re.sub(r"\\begin\s*\{document\}\s*", "\n", text)
    text = re.sub(r"\\end\s*\{document\}\s*", "\n", text)
    text = re.sub(r"\\frontmatter\s*", "\n", text)
    text = re.sub(r"\\mainmatter\s*", "\n", text)
    text = re.sub(r"\\backmatter\s*", "\n", text)
    text = re.sub(r"\\linespread\s*\{[^}]*\}\s*", "\n", text)
    text = re.sub(r"\\zihao\s*\{[^}]*\}\s*", "\n", text)
    text = re.sub(r"\\tableofcontents\s*", "\n**[目录]**\n\n", text)
    text = re.sub(r"\\intotoc\s*\{[^}]*\}\s*", "", text)
    text = re.sub(r"\\bibliography\s*\{[^}]*\}\s*", "\n**[参考文献]**\n\n", text)

    # 图表环境：整块替换为题注 + 占位
    text = re.sub(
        r"\\begin\s*\{figure\*?\}[^\\]*(?:\\[^\\]*|[^\\])*?\\end\s*\{figure\*?\}",
        extract_figure,
        text,
        flags=re.DOTALL,
    )
    text = re.sub(
        r"\\begin\s*\{table\*?\}[^\\]*(?:\\[^\\]*|[^\\])*?\\end\s*\{table\*?\}",
        extract_table,
        text,
        flags=re.DOTALL,
    )

    # 其他常见环境：只保留内部文字或去掉
    text = re.sub(
        r"\\begin\s*\{tikzpicture\}.*?\\end\s*\{tikzpicture\}",
        "[图]",
        text,
        flags=re.DOTALL,
    )
    text = re.sub(r"\\begin\s*\{axis\}.*?\\end\s*\{axis\}", "[图]", text, flags=re.DOTALL)
    text = re.sub(r"\\includegraphics\s*(\[[^]]*\])?\s*\{[^}]*\}", "[图]", text)
    text = re.sub(r"\\addplot[^;]*;", "", text)
    text = re.sub(r"\\pgfplotsextra\s*\{[^}]*(?:\{[^}]*\}[^}]*)*\}", "", text, flags=re.DOTALL)

    # 章节标题
    text = re.sub(r"\\chapter\s*\{([^}]*)\}(\s*\\label\s*\{[^}]*\})?", r"\n\n# \1\n\n", text)
    text = re.sub(r"\\chapter\*\s*\{([^}]*)\}.*", r"\n\n# \1\n\n", text)
    text = re.sub(r"\\section\s*\{([^}]*)\}(\s*\\label\s*\{[^}]*\})?", r"\n\n## \1\n\n", text)
    text = re.sub(r"\\section\*\s*\{([^}]*)\}.*", r"\n\n## \1\n\n", text)
    text = re.sub(r"\\subsection\s*\{([^}]*)\}(\s*\\label\s*\{[^}]*\})?", r"\n\n### \1\n\n", text)
    text = re.sub(r"\\subsection\*\s*\{([^}]*)\}.*", r"\n\n### \1\n\n", text)
    text = re.sub(r"\\subsubsection\s*\{([^}]*)\}(\s*\\label\s*\{[^}]*\})?", r"\n\n#### \1\n\n", text)
    text = re.sub(r"\\paragraph\s*\{([^}]*)\}.*", r"\n\n#### \1\n\n", text)

    # 列表
    text = re.sub(r"\\begin\s*\{enumerate\}\s*(\[[^\]]*\])?", "\n", text)
    text = re.sub(r"\\end\s*\{enumerate\}", "\n", text)
    text = re.sub(r"\\begin\s*\{itemize\}", "\n", text)
    text = re.sub(r"\\end\s*\{itemize\}", "\n", text)
    text = re.sub(r"\\item\s+", "\n- ", text)

    # 引用与标签
    text = re.sub(r"\\cite(p|t)?\s*\{([^}]+)\}", r"[\2]", text)
    text = re.sub(r"\\cite\s*\{([^}]+)\}", r"[\1]", text)
    text = re.sub(r"\\ref\s*\{([^}]+)\}", r"[\1]", text)
    text = re.sub(r"\\label\s*\{([^}]+)\}", "", text)

    # 字体与格式
    text = re.sub(r"\\textbf\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", r"**\1**", text)
    text = re.sub(r"\\textit\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", r"*\1*", text)
    text = re.sub(r"\\emph\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", r"*\1*", text)
    text = re.sub(r"\\texttt\s*\{([^}]*)\}", r"`\1`", text)
    text = re.sub(r"\\url\s*\{([^}]*)\}", r"\1", text)

    # 公式：保留行内与独立公式
    text = re.sub(r"\\\[\s*", "\n$$\n", text)
    text = re.sub(r"\\\]\s*", "\n$$\n", text)
    text = re.sub(r"\\begin\s*\{equation\*?\}", "\n$$\n", text)
    text = re.sub(r"\\end\s*\{equation\*?\}", "\n$$\n", text)
    text = re.sub(r"\\begin\s*\{align\*?\}", "\n$$\n", text)
    text = re.sub(r"\\end\s*\{align\*?\}", "\n$$\n", text)
    text = re.sub(r"\\\\", "\n", text)  # 换行符（在公式/表中）

    # 杂项
    text = re.sub(r"~\s*", " ", text)  # LaTeX 不可断空格 -> 空格
    text = re.sub(r"\\quad\s*", " ", text)
    text = re.sub(r"\\qquad\s*", "  ", text)
    text = re.sub(r"\\;", " ", text)
    text = re.sub(r"\\,", " ", text)
    text = re.sub(r"\\hline", "\n---\n", text)
    text = re.sub(r"\\caption\s*\{([^}]*(?:\{[^}]*\}[^}]*)*)\}", r"\n**题注:** \1\n", text)
    text = re.sub(r"\\addcontentsline\s*\{[^}]*\}\s*\{[^}]*\}\s*\{[^}]*\}", "", text)

    # 多余空行
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip()


def build_doc() -> str:
    """按顺序拼接前置、正文、后置并转换为 MD."""
    parts = []

    # 标题（从 Frontpages 抽一行或固定）
    parts.append("# 基于倒排索引的高维稀疏向量检索研究与实现\n")
    parts.append("（审阅用 Markdown，由 TeX 自动生成）\n")

    for name in FRONT_TEX:
        path = MYTHESIS / name
        raw = read_tex(path)
        parts.append(latex_to_md(raw))
        parts.append("\n\n---\n\n")

    parts.append("\n\n## 正文\n\n")

    for name in CHAPTERS:
        path = MYTHESIS / name
        raw = read_tex(path)
        parts.append(latex_to_md(raw))
        parts.append("\n\n")

    for name in BACK_TEX:
        path = MYTHESIS / name
        raw = read_tex(path)
        parts.append(latex_to_md(raw))
        parts.append("\n\n")

    return "\n".join(parts).strip()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="将论文 TeX 生成审阅用 Markdown 文档。"
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"输出 .md 路径，默认: {DEFAULT_OUTPUT}",
    )
    args = parser.parse_args()
    out = args.output if args.output.is_absolute() else ROOT / args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    md = build_doc()
    out.write_text(md, encoding="utf-8")
    print(f"[完成] 已生成: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
