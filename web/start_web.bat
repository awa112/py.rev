@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 serve.py
  goto :eof
)
where python >nul 2>nul
if not errorlevel 1 (
  python serve.py
  goto :eof
)
echo 找不到 Python。请先安装 Python 3，或直接使用安卓 App。
pause
