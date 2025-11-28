import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox

def install_with_uv():
    """使用uv安装依赖（使用清华镜像源）"""
    packages = ['pystray', 'pynput', 'pillow']
    
    print("正在使用uv安装依赖（清华镜像源）...")
    
    for package in packages:
        try:
            print(f"安装 {package}...")
            # 使用uv添加包，指定清华镜像源
            result = subprocess.run([
                'uv', 'add', package, '--index', 'https://pypi.tuna.tsinghua.edu.cn/simple'
            ], capture_output=True, text=True, check=True)
            print(f"✓ {package} 安装成功")
        except subprocess.CalledProcessError as e:
            print(f"✗ {package} 安装失败: {e}")
            # 如果指定镜像失败，尝试不指定镜像
            try:
                print(f"尝试不使用镜像安装 {package}...")
                subprocess.run(['uv', 'add', package], check=True)
                print(f"✓ {package} 安装成功")
            except subprocess.CalledProcessError:
                print(f"✗ {package} 完全安装失败")
                return False
    return True

def setup_uv_index():
    """配置uv使用清华镜像源"""
    try:
        print("配置清华镜像源...")
        # 添加清华镜像源到uv配置
        subprocess.run([
            'uv', 'index', 'add', 'tuna',
            'https://pypi.tuna.tsinghua.edu.cn/simple'
        ], check=True)
        print("✓ 清华镜像源配置成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"镜像源配置失败，将使用默认源: {e}")
        return False

def create_batch_file():
    """创建批处理文件用于调试"""
    batch_content = """@echo off
uv run diary_app.py
pause
"""
    with open('run_diary.bat', 'w', encoding='utf-8') as f:
        f.write(batch_content)

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    
    try:
        print("正在安装依赖包...")
        
        # 先尝试配置镜像源
        setup_uv_index()
        
        # 使用uv安装依赖
        success = install_with_uv()
        
        if success:
            create_batch_file()
            
            messagebox.showinfo("安装完成", 
                "简易日记本安装完成！\n\n"
                "程序特性：\n"
                "• 开机自动启动\n"
                "• 快捷键 Ctrl+Alt+D 唤出窗口\n"
                "• 系统托盘图标操作\n"
                "• 所有日记保存在一个文件中\n\n"
                "日记文件位置：桌面\\我的日记.txt\n\n"
                "运行方式：\n"
                "uv run diary_app.py")
        else:
            messagebox.showwarning("安装警告", 
                "部分依赖安装失败！\n\n"
                "请手动运行以下命令：\n"
                "uv add pystray pynput pillow\n\n"
                "或使用镜像源：\n"
                "uv add pystray pynput pillow --index https://pypi.tuna.tsinghua.edu.cn/simple")
            
    except Exception as e:
        messagebox.showerror("安装失败", f"安装过程中出现错误：{e}")