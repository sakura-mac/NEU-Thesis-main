@echo off
chcp 65001 >nul
cd /d "%~dp0\.."

echo === DyLB-IVF Thesis Build (Windows) ===

xelatex -interaction=nonstopmode -output-directory=Tmp/MyThesis MyThesis/Thesis.tex
if errorlevel 1 goto :fail

bibtex Tmp/MyThesis/Thesis
if errorlevel 1 goto :fail

xelatex -interaction=nonstopmode -output-directory=Tmp/MyThesis MyThesis/Thesis.tex
if errorlevel 1 goto :fail

xelatex -interaction=nonstopmode -output-directory=Tmp/MyThesis MyThesis/Thesis.tex
if errorlevel 1 goto :fail

echo === Done: Tmp\MyThesis\Thesis.pdf ===
pause
exit /b 0

:fail
echo === Build FAILED ===
pause
exit /b 1
