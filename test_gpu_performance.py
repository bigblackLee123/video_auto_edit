#!/usr/bin/env python
"""
GPU性能测试脚本
比较CPU和GPU处理速度
"""

import time
import numpy as np
import cv2
from src.utils.gpu_utils import GPUUtils

def test_image_processing_performance():
    """测试图像处理性能"""
    print("🚀 GPU性能测试")
    print("=" * 50)
    
    # 创建测试图像
    test_sizes = [
        (480, 640),    # 标清
        (720, 1280),   # 高清  
        (1080, 1920),  # 全高清
    ]
    
    gpu_utils = GPUUtils()
    
    if not gpu_utils.gpu_available:
        print("❌ GPU不可用，无法进行性能测试")
        return
    
    print(f"🎮 GPU设备: {gpu_utils.gpu_devices[0]['name']}")
    print(f"💾 GPU内存: {gpu_utils.gpu_devices[0]['total_memory'] // 1024 // 1024} MB")
    print()
    
    for h, w in test_sizes:
        print(f"📏 测试分辨率: {w}x{h}")
        
        # 创建测试图像
        test_image = np.random.randint(0, 256, (h, w, 3), dtype=np.uint8)
        
        # CPU版本测试
        print("  🖥️ CPU处理...")
        start_time = time.time()
        for _ in range(10):
            # 图像缩放
            resized_cpu = cv2.resize(test_image, (w//2, h//2))
            # 添加噪声
            noise = np.random.normal(0, 25, test_image.shape).astype(np.float32)
            noisy_cpu = np.clip(test_image.astype(np.float32) + noise, 0, 255).astype(np.uint8)
        
        cpu_time = time.time() - start_time
        
        # GPU版本测试
        print("  🚀 GPU处理...")
        start_time = time.time()
        for _ in range(10):
            # GPU图像缩放
            resized_gpu = gpu_utils.resize_image_gpu(test_image, (w//2, h//2))
            # GPU噪声添加
            noisy_gpu = gpu_utils.add_noise_gpu(test_image, 0.1)
        
        gpu_time = time.time() - start_time
        
        # 计算加速比
        speedup = cpu_time / gpu_time if gpu_time > 0 else float('inf')
        
        print(f"  ⏱️ CPU时间: {cpu_time:.3f}秒")
        print(f"  ⚡ GPU时间: {gpu_time:.3f}秒")
        print(f"  📈 加速比: {speedup:.2f}x")
        print()

def test_memory_usage():
    """测试内存使用情况"""
    print("💾 内存使用测试")
    print("=" * 30)
    
    gpu_utils = GPUUtils()
    
    if not gpu_utils.gpu_available:
        print("❌ GPU不可用")
        return
    
    # 获取初始内存
    initial_memory = gpu_utils.get_memory_info()
    print(f"初始GPU内存: {initial_memory['used']//1024//1024} MB / {initial_memory['total']//1024//1024} MB")
    
    # 创建大图像
    large_image = np.random.randint(0, 256, (2160, 3840, 3), dtype=np.uint8)  # 4K图像
    print(f"创建4K测试图像: {large_image.shape}")
    
    # 处理图像
    start_time = time.time()
    for i in range(5):
        processed = gpu_utils.add_noise_gpu(large_image, 0.1)
        if i == 0:
            current_memory = gpu_utils.get_memory_info()
            print(f"处理中GPU内存: {current_memory['used']//1024//1024} MB / {current_memory['total']//1024//1024} MB")
    
    process_time = time.time() - start_time
    print(f"5次4K图像处理时间: {process_time:.3f}秒")
    
    # 清理内存
    gpu_utils.clear_memory()
    final_memory = gpu_utils.get_memory_info()
    print(f"清理后GPU内存: {final_memory['used']//1024//1024} MB / {final_memory['total']//1024//1024} MB")

def test_batch_optimization():
    """测试批处理优化"""
    print("🔄 批处理优化测试")
    print("=" * 35)
    
    gpu_utils = GPUUtils()
    
    if not gpu_utils.gpu_available:
        print("❌ GPU不可用")
        return
    
    # 测试不同批处理大小
    batch_sizes = [1, 2, 4, 8]
    image_size = (720, 1280, 3)
    
    print(f"测试图像大小: {image_size}")
    print()
    
    for batch_size in batch_sizes:
        # 创建批次图像
        batch_images = [np.random.randint(0, 256, image_size, dtype=np.uint8) for _ in range(batch_size)]
        
        # 测试处理时间
        start_time = time.time()
        for _ in range(20 // batch_size):  # 总共处理20张图
            for img in batch_images:
                processed = gpu_utils.add_noise_gpu(img, 0.1)
        
        batch_time = time.time() - start_time
        per_image_time = batch_time / 20
        
        print(f"批大小 {batch_size}: {batch_time:.3f}秒总时间, {per_image_time:.4f}秒/图像")

def main():
    """主测试函数"""
    print("🎯 视频自动编辑系统 - GPU性能测试")
    print("=" * 60)
    
    try:
        # 检查GPU可用性
        gpu_utils = GPUUtils()
        if not gpu_utils.gpu_available:
            print("❌ GPU不可用，请检查CuPy安装")
            return
        
        system_info = gpu_utils.get_system_info()
        print(f"✅ GPU设备: {system_info['gpu_devices'][0]['name']}")
        print(f"✅ CuPy版本: {'可用' if system_info['cupy_available'] else '不可用'}")
        print()
        
        # 运行性能测试
        test_image_processing_performance()
        test_memory_usage()
        test_batch_optimization()
        
        print("🎉 GPU性能测试完成！")
        print("\n💡 使用建议:")
        print("  - 使用 --gpu 参数启用GPU加速")
        print("  - 调整 --batch-size 参数优化性能")
        print("  - 监控GPU内存使用避免溢出")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()