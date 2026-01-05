#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
run_crypto_system.py - 混合加解密系统启动脚本
同时启动后端API服务和提供前端访问说明
"""

import subprocess
import sys
import os
import threading
import time
import webbrowser


def start_api_server():
    """启动API服务器"""
    os.system('python crypto_api.py')


def main():
    print("=" * 60)
    print("🔐 混合加解密系统启动脚本")
    print("=" * 60)
    print("\n系统包含以下组件:")
    print("1. 后端API服务 (Flask) - 端口 5000")
    print("2. 前端界面 (crypto_ui.html)")
    print("3. 集成密码系统 (Python后端)")
    print("\n" + "=" * 60)
    
    # 检查必要的依赖
    try:
        import flask
        import flask_cors
    except ImportError:
        print("❌ 缺少必要的依赖包，请先安装:")
        print("   pip install flask flask-cors")
        return
    
    print("✅ 依赖检查通过")
    
    # 启动API服务器
    print("\n🚀 启动后端API服务...")
    api_thread = threading.Thread(target=start_api_server)
    api_thread.daemon = True
    api_thread.start()
    
    # 等待API服务启动
    time.sleep(3)
    
    print("\n✅ 后端API服务已启动")
    print("🌐 API服务地址: http://localhost:5000")
    print("📋 API文档: 访问 http://localhost:5000 查看所有可用接口")
    
    print("\n" + "=" * 60)
    print("前端界面使用说明:")
    print("=" * 60)
    print("1. 打开浏览器访问: crypto_ui.html 文件")
    print("2. 或者直接打开文件: file:///" + os.path.abspath("crypto_ui.html"))
    print("\n功能模块:")
    print("- 混合加密: 结合AES、RSA和HMAC的安全加密")
    print("- AES加密: 高效对称加密算法")
    print("- RSA加密: 非对称加密算法")
    print("- HMAC认证: 消息完整性验证")
    print("- 安全配置: 配置文件加密存储")
    print("\n💡 提示: 确保后端API服务正在运行，前端才能正常工作")
    print("=" * 60)
    
    # 尝试打开前端界面
    try:
        webbrowser.open('file://' + os.path.abspath('crypto_ui.html'))
        print("\n🌐 已尝试自动打开前端界面")
    except:
        print(f"\n🔗 请手动打开浏览器访问: {os.path.abspath('crypto_ui.html')}")
    
    print("\n⚠️  按 Ctrl+C 停止服务")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 正在停止服务...")
        print("👋 混合加解密系统已停止")


if __name__ == "__main__":
    main()