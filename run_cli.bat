@echo off
chcp 65001 >nul
REM 视频自动编辑系统 - 命令行启动脚本

REM 检查虚拟环境
if exist "venv\Scripts\activate.bat" (
    echo 激活虚拟环境...
    call venv\Scripts\activate.bat
)

REM 运行主程序
python main.py %*

REM 如果没有参数，显示帮助
if "%~1"=="" (
    echo.
    echo 使用示例:
    echo   run_cli.bat -i input.mp4 -o output.mp4
    echo   run_cli.bat -i *.mp4 -o ./output/
    echo   run_cli.bat --help
    echo.
    pause
)