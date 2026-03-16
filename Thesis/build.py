#!/usr/bin/env python3
"""在本文件夹内构建论文，输出到 Tmp/。本文件夹可整体移出，独立使用。"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

# 工作目录 = 本脚本所在目录（即本论文文件夹）
ROOT = Path(__file__).resolve().parent
DEFAULT_TEX = Path("Thesis.tex")
DEFAULT_OUTDIR = Path("Tmp")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="在本文件夹内构建论文（xelatex + BibTeX/Biber）。"
    )
    parser.add_argument(
        "--tex",
        type=Path,
        default=DEFAULT_TEX,
        help=f"主 .tex 文件。默认: {DEFAULT_TEX}",
    )
    parser.add_argument(
        "--outdir",
        type=Path,
        default=DEFAULT_OUTDIR,
        help=f"输出目录。默认: {DEFAULT_OUTDIR}",
    )
    parser.add_argument(
        "--bib",
        choices=("bibtex", "biber", "none"),
        default="bibtex",
        help="参考文献工具。默认: bibtex",
    )
    parser.add_argument(
        "--compiler",
        default="xelatex",
        help="TeX 编译器。默认: xelatex",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="构建前删除输出目录中的辅助文件。",
    )
    parser.add_argument(
        "--error-stop",
        action="store_true",
        help="首次 TeX 报错即停止。",
    )
    return parser.parse_args()


def require_command(name: str) -> None:
    if shutil.which(name) is None:
        raise FileNotFoundError(f"未找到命令: {name}")


def run(cmd: list[str], cwd: Path) -> None:
    print(f"[run] {' '.join(cmd)}")
    completed = subprocess.run(cmd, cwd=cwd)
    if completed.returncode != 0:
        raise subprocess.CalledProcessError(completed.returncode, cmd)


def clean_aux_files(outdir: Path, jobname: str) -> None:
    for suffix in (
        ".aux", ".bbl", ".bcf", ".blg", ".fdb_latexmk", ".fls",
        ".log", ".out", ".run.xml", ".synctex.gz", ".toc",
    ):
        target = outdir / f"{jobname}{suffix}"
        if target.exists():
            target.unlink()


def main() -> int:
    args = parse_args()
    tex_rel = args.tex
    outdir_rel = args.outdir
    tex_path = ROOT / tex_rel
    outdir = ROOT / outdir_rel

    if not tex_path.exists():
        print(f"[error] 未找到: {tex_path}", file=sys.stderr)
        return 1

    require_command(args.compiler)
    if args.bib != "none":
        require_command(args.bib)

    outdir.mkdir(parents=True, exist_ok=True)
    jobname = tex_path.stem
    interaction = "errorstopmode" if args.error_stop else "nonstopmode"

    if args.clean:
        clean_aux_files(outdir, jobname)

    # 工作目录 = 本文件夹（ROOT），主文件与输出路径均相对 ROOT
    tex_cmd = [
        args.compiler,
        f"-interaction={interaction}",
        f"-output-directory={outdir_rel.as_posix()}",
        tex_rel.as_posix(),
    ]

    try:
        run(tex_cmd, ROOT)
        if args.bib != "none":
            bib_target = (outdir_rel / jobname).as_posix()
            run([args.bib, bib_target], ROOT)
            run(tex_cmd, ROOT)
            run(tex_cmd, ROOT)
    except FileNotFoundError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError:
        print("[error] 构建失败。", file=sys.stderr)
        return 1

    print(f"[done] {outdir_rel / f'{jobname}.pdf'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
