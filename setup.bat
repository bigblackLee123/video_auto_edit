@echo off
chcp 65001 >nul
echo.
echo ====================================
echo     视频自动编辑系统 - 安装脚本
echo     Video Auto Edit System Setup
echo ====================================
echo.

REM 检查Python是否已安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 错误: 未检测到Python环境
    echo 请先安装Python 3.8+，下载地址: https://www.python.org/
    pause
    exit /b 1
)

REM 显示Python版本
echo ✅ Python环境检测成功
python --version

REM 检查pip是否可用
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 错误: pip不可用
    echo 请确保pip已正确安装
    pause
    exit /b 1
)

echo ✅ pip环境检测成功

REM 升级pip
echo.
echo 📦 正在升级pip...
python -m pip install --upgrade pip

REM 检查CUDA是否可用（可选）
echo.
echo 🔍 检查CUDA环境...
nvidia-smi >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ 检测到NVIDIA GPU，将安装CUDA版本的依赖
    set CUDA_AVAILABLE=1
) else (
    echo ⚠️  未检测到NVIDIA GPU，将安装CPU版本的依赖
    set CUDA_AVAILABLE=0
)

REM 创建虚拟环境（可选）
echo.
set /p CREATE_VENV="是否创建虚拟环境？(y/n, 推荐): "
if /i "%CREATE_VENV%"=="y" (
    echo 📁 正在创建虚拟环境...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ❌ 虚拟环境创建失败
        pause
        exit /b 1
    )
    
    echo 🔄 激活虚拟环境...
    call venv\Scripts\activate.bat
    
    echo ✅ 虚拟环境已创建并激活
)

REM 安装基础依赖
echo.
echo 📦 正在安装基础依赖包...
pip install opencv-python==4.8.1.78
if %errorlevel% neq 0 (
    echo ❌ OpenCV安装失败
    pause
    exit /b 1
)

pip install opencv-contrib-python==4.8.1.78
pip install ffmpeg-python==0.2.0
pip install moviepy==1.0.3
pip install numpy>=1.24.0
pip install Pillow>=10.0.0
pip install scikit-image>=0.21.0

REM 安装异步处理依赖
echo 📦 安装异步处理依赖...
pip install aiofiles>=23.0.0
pip install asyncio-throttle>=1.0.2

REM 安装配置和工具
echo 📦 安装配置和工具依赖...
pip install pyyaml>=6.0
pip install tqdm>=4.65.0
pip install psutil>=5.9.0

REM 安装GUI依赖
echo 📦 安装GUI依赖...
pip install customtkinter>=5.2.0

REM 安装音频处理依赖
echo 📦 安装音频处理依赖...
pip install librosa>=0.10.0
pip install soundfile>=0.12.0

REM 根据CUDA环境安装GPU加速依赖
if "%CUDA_AVAILABLE%"=="1" (
    echo 🚀 安装GPU加速依赖...
    pip install cupy-cuda12x>=12.0.0
    if %errorlevel% neq 0 (
        echo ⚠️  CuPy安装失败，将使用CPU模式
    ) else (
        echo ✅ GPU加速支持已安装
    )
    
    pip install numba>=0.58.0
) else (
    echo 📦 安装CPU版本的数值计算库...
    pip install numba>=0.58.0
)

REM 安装剩余依赖
echo 📦 安装其他依赖...
pip install pathlib2>=2.3.7

REM 检查FFmpeg是否已安装
echo.
echo 🔍 检查FFmpeg环境...
ffmpeg -version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  FFmpeg未检测到
    echo 请手动安装FFmpeg:
    echo 1. 从 https://ffmpeg.org/download.html 下载
    echo 2. 解压并添加到系统PATH环境变量
    echo 3. 或者将ffmpeg.exe放到项目目录下
    echo.
    set /p CONTINUE="是否继续安装？(y/n): "
    if /i "%CONTINUE%" neq "y" (
        pause
        exit /b 1
    )
) else (
    echo ✅ FFmpeg环境检测成功
    ffmpeg -version | findstr "ffmpeg version"
)

REM 创建必要的目录
echo.
echo 📁 创建项目目录结构...
if not exist "input" mkdir input
if not exist "output" mkdir output
if not exist "assets\textures" mkdir assets\textures
if not exist "assets\temp" mkdir assets\temp

REM 下载示例纹理（可选）
echo.
set /p DOWNLOAD_TEXTURES="是否下载示例纹理文件？(y/n): "
if /i "%DOWNLOAD_TEXTURES%"=="y" (
    echo 📥 正在下载示例纹理...
    REM 这里可以添加下载示例纹理的代码
    echo ⚠️  请手动将纹理文件放入 assets\textures\ 目录
)

REM 运行基础测试
echo.
echo 🧪 运行基础测试...
python -c "import cv2; print('OpenCV版本:', cv2.__version__)"
python -c "import numpy; print('NumPy版本:', numpy.__version__)"
python -c "from config import ConfigManager; print('配置模块测试通过')"
python -c "from src import VideoProcessor; print('视频处理模块测试通过')"

if %errorlevel% neq 0 (
    echo ❌ 基础测试失败，请检查安装
    pause
    exit /b 1
)

REM 创建启动脚本
echo.
echo 📝 创建启动脚本...

REM 创建命令行启动脚本
echo @echo off > run_cli.bat
echo chcp 65001 ^>nul >> run_cli.bat
if "%CREATE_VENV%"=="y" (
    echo call venv\Scripts\activate.bat >> run_cli.bat
)
echo python main.py %%* >> run_cli.bat

REM 创建GUI启动脚本
echo @echo off > run_gui.bat
echo chcp 65001 ^>nul >> run_gui.bat
if "%CREATE_VENV%"=="y" (
    echo call venv\Scripts\activate.bat >> run_gui.bat
)
echo python main.py --gui >> run_gui.bat

echo ✅ 启动脚本已创建
echo    - run_cli.bat: 命令行模式
echo    - run_gui.bat: 图形界面模式

REM 完成安装
echo.
echo ====================================
echo ✅ 安装完成！
echo ====================================
echo.
echo 🚀 使用方法:
echo 1. 命令行模式: run_cli.bat -i input.mp4 -o output.mp4
echo 2. 图形界面: run_gui.bat
echo 3. 查看帮助: run_cli.bat --help
echo.
echo 📁 项目目录:
echo - input\     : 输入视频文件
echo - output\    : 输出视频文件  
echo - assets\    : 资源文件目录
echo - config\    : 配置文件目录
echo.
echo 📖 更多信息请查看 README.md
echo.

REM 询问是否立即运行GUI
set /p RUN_GUI="是否立即启动图形界面？(y/n): "
if /i "%RUN_GUI%"=="y" (
    echo 🚀 启动图形界面...
    start run_gui.bat
)

echo.
echo 感谢使用视频自动编辑系统！
pause