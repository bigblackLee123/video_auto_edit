#!/usr/bin/env python
"""
视频自动编辑系统 - 功能测试脚本
"""

import sys
import numpy as np
import cv2
from pathlib import Path

def test_imports():
    """测试所有模块导入"""
    print("🧪 测试模块导入...")
    
    try:
        from config.settings import ConfigManager
        print("✅ 配置管理模块导入成功")
    except Exception as e:
        print(f"❌ 配置管理模块导入失败: {e}")
        return False
    
    try:
        from src.video_processor import VideoProcessor
        print("✅ 视频处理核心模块导入成功")
    except Exception as e:
        print(f"❌ 视频处理核心模块导入失败: {e}")
        return False
    
    try:
        from src.effects.crop import CropEffect
        from src.effects.border import BorderEffect
        from src.effects.noise import NoiseEffect
        from src.effects.texture import TextureEffect
        print("✅ 所有效果模块导入成功")
    except Exception as e:
        print(f"❌ 效果模块导入失败: {e}")
        return False
    
    try:
        from src.utils.md5_utils import MD5Utils
        from src.utils.gpu_utils import GPUUtils
        from src.utils.async_utils import AsyncUtils
        print("✅ 工具模块导入成功")
    except Exception as e:
        print(f"❌ 工具模块导入失败: {e}")
        return False
    
    return True

def test_opencv():
    """测试OpenCV功能"""
    print("\n📷 测试OpenCV功能...")
    
    try:
        print(f"✅ OpenCV版本: {cv2.__version__}")
        
        # 创建测试图像
        test_image = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        
        # 测试基本操作
        gray = cv2.cvtColor(test_image, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(test_image, (5, 5), 0)
        
        print("✅ OpenCV基本操作测试成功")
        return True
        
    except Exception as e:
        print(f"❌ OpenCV测试失败: {e}")
        return False

def test_config():
    """测试配置系统"""
    print("\n⚙️ 测试配置系统...")
    
    try:
        from config.settings import ConfigManager
        
        config = ConfigManager()
        
        # 测试获取配置
        video_config = config.get_video_config()
        gpu_config = config.get_gpu_config()
        effects_config = config.get_effects_config()
        
        print("✅ 配置系统基本功能测试成功")
        
        # 测试设置配置
        config.set("test.value", 123)
        assert config.get("test.value") == 123
        
        print("✅ 配置读写功能测试成功")
        return True
        
    except Exception as e:
        print(f"❌ 配置系统测试失败: {e}")
        return False

def test_effects():
    """测试效果模块"""
    print("\n🎨 测试效果模块...")
    
    try:
        from src.effects.crop import CropEffect
        from src.effects.border import BorderEffect
        from src.effects.noise import NoiseEffect
        from src.effects.texture import TextureEffect
        
        # 创建测试图像
        test_frame = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        
        # 测试裁切效果
        crop_config = {"enabled": True, "crop_percentage": 0.8}
        crop_effect = CropEffect(crop_config)
        cropped = crop_effect.apply(test_frame)
        print("✅ 裁切效果测试成功")
        
        # 测试边框效果
        border_config = {"enabled": True, "width": 10, "color": [255, 255, 255], "style": "solid"}
        border_effect = BorderEffect(border_config)
        bordered = border_effect.apply(test_frame)
        print("✅ 边框效果测试成功")
        
        # 测试噪声效果
        noise_config = {"enabled": True, "intensity": 0.1, "type": "gaussian"}
        noise_effect = NoiseEffect(noise_config)
        noisy = noise_effect.apply(test_frame)
        print("✅ 噪声效果测试成功")
        
        # 测试纹理效果
        texture_config = {"enabled": True, "opacity": 0.3, "blend_mode": "overlay", "texture_path": "assets/textures/"}
        texture_effect = TextureEffect(texture_config)
        textured = texture_effect.apply(test_frame)
        print("✅ 纹理效果测试成功")
        
        return True
        
    except Exception as e:
        print(f"❌ 效果模块测试失败: {e}")
        return False

def test_video_processor():
    """测试视频处理器"""
    print("\n🎬 测试视频处理器...")
    
    try:
        from config.settings import ConfigManager
        from src.video_processor import VideoProcessor
        
        config = ConfigManager()
        processor = VideoProcessor(config)
        
        # 测试基本功能
        stats = processor.get_processing_stats()
        print("✅ 视频处理器初始化成功")
        
        # 测试效果预览
        test_frame = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        previews = processor.preview_effects(test_frame, ['crop', 'border'])
        print("✅ 效果预览功能测试成功")
        
        return True
        
    except Exception as e:
        print(f"❌ 视频处理器测试失败: {e}")
        return False

def test_system_info():
    """显示系统信息"""
    print("\n📊 系统信息:")
    
    try:
        from src.utils.gpu_utils import GPUUtils
        
        gpu_utils = GPUUtils()
        system_info = gpu_utils.get_system_info()
        
        print(f"  💻 CPU核心数: {system_info['cpu_count']}")
        print(f"  🖥️ 系统内存: {system_info['system_memory'] // (1024**3)} GB")
        print(f"  🚀 GPU可用: {'是' if system_info['gpu_available'] else '否'}")
        print(f"  📦 OpenCV可用: {'是' if system_info['opencv_available'] else '否'}")
        print(f"  🔧 CuPy可用: {'是' if system_info['cupy_available'] else '否'}")
        
        if system_info['gpu_available']:
            print(f"  🎮 GPU设备数: {len(system_info['gpu_devices'])}")
            for i, device in enumerate(system_info['gpu_devices']):
                print(f"    GPU {i}: {device['name']}")
        
    except Exception as e:
        print(f"❌ 系统信息获取失败: {e}")

def main():
    """主测试函数"""
    print("🔍 视频自动编辑系统 - 功能测试")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_opencv,
        test_config,
        test_effects,
        test_video_processor
    ]
    
    passed = 0
    total = len(tests)
    
    for test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ 测试异常: {e}")
    
    # 显示系统信息
    test_system_info()
    
    print("\n" + "=" * 50)
    print(f"📈 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！系统运行正常。")
        print("\n💡 使用建议:")
        print("  - 运行 'python main.py --gui' 启动图形界面")
        print("  - 运行 'python main.py --help' 查看命令行选项")
        print("  - 将视频文件放入 'input/' 目录")
        print("  - 处理后的视频将保存在 'output/' 目录")
    else:
        print("⚠️ 部分测试失败，请检查相关模块。")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)