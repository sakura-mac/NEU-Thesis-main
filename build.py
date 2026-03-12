#!/usr/bin/env python3
"""Build the thesis with xelatex/bibtex or xelatex/biber.

Default behavior matches the current customized thesis workflow:
    MyThesis/Thesis.tex -> Tmp/MyThesis/
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DEFAULT_TEX = Path("MyThesis/Thesis.tex")
DEFAULT_OUTDIR = Path("Tmp/MyThesis")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the NEU thesis project with xelatex and BibTeX/Biber."
    )
    parser.add_argument(
        "--tex",
        type=Path,
        default=DEFAULT_TEX,
        help="Main .tex file relative to project root. Default: MyThesis/Thesis.tex",
    )
    parser.add_argument(
        "--outdir",
        type=Path,
        default=DEFAULT_OUTDIR,
        help="Output directory relative to project root. Default: Tmp/MyThesis",
    )
    parser.add_argument(
        "--bib",
        choices=("bibtex", "biber", "none"),
        default="bibtex",
        help="Bibliography tool to use. Default: bibtex",
    )
    parser.add_argument(
        "--compiler",
        default="xelatex",
        help="TeX compiler executable. Default: xelatex",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Remove common auxiliary files in the output directory before building.",
    )
    parser.add_argument(
        "--error-stop",
        action="store_true",
        help="Stop immediately on the first TeX error. Default behavior uses nonstopmode.",
    )
    return parser.parse_args()


def require_command(name: str) -> None:
    if shutil.which(name) is None:
        raise FileNotFoundError(f"Required command not found in PATH: {name}")


def run(cmd: list[str], cwd: Path) -> None:
    print(f"[run] {' '.join(cmd)}")
    completed = subprocess.run(cmd, cwd=cwd)
    if completed.returncode != 0:
        raise subprocess.CalledProcessError(completed.returncode, cmd)


def clean_aux_files(outdir: Path, jobname: str) -> None:
    suffixes = [
        ".aux",
        ".bbl",
        ".bcf",
        ".blg",
        ".fdb_latexmk",
        ".fls",
        ".log",
        ".out",
        ".run.xml",
        ".synctex.gz",
        ".toc",
    ]
    for suffix in suffixes:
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
        print(f"[error] TeX file not found: {tex_path}", file=sys.stderr)
        return 1

    require_command(args.compiler)
    if args.bib != "none":
        require_command(args.bib)

    outdir.mkdir(parents=True, exist_ok=True)

    jobname = tex_path.stem
    interaction = "errorstopmode" if args.error_stop else "nonstopmode"

    if args.clean:
        clean_aux_files(outdir, jobname)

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
        print("[error] Build failed.", file=sys.stderr)
        return 1

    pdf_path = outdir_rel / f"{jobname}.pdf"
    print(f"[done] Build finished: {pdf_path.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
