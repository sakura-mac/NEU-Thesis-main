@echo off
setlocal
chcp 65001 >nul

cd /d "%~dp0"

set "OUT_DIR=Tmp/MyThesis"
set "ENTRY_FILE=MyThesis/Thesis.tex"
set "ENTRY_BASE=Thesis"

if not exist "%OUT_DIR%" mkdir "%OUT_DIR%"

echo === Building thesis with XeLaTeX + BibTeX ===
xelatex -interaction=nonstopmode -output-directory="%OUT_DIR%" "%ENTRY_FILE%"
if errorlevel 1 goto :fail

bibtex "%OUT_DIR%/%ENTRY_BASE%"
if errorlevel 1 goto :fail

xelatex -interaction=nonstopmode -output-directory="%OUT_DIR%" "%ENTRY_FILE%"
if errorlevel 1 goto :fail

xelatex -interaction=nonstopmode -output-directory="%OUT_DIR%" "%ENTRY_FILE%"
if errorlevel 1 goto :fail

echo === Done: %OUT_DIR%/%ENTRY_BASE%.pdf ===
exit /b 0

:fail
echo === Build FAILED ===
exit /b 1
