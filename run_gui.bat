@echo off
chcp 65001 >nul
REM 视频自动编辑系统 - GUI启动脚本

REM 检查虚拟环境
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

REM 启动GUI
python main.py --gui

pause