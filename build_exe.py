# import os
# import subprocess
# import sys

# def build_executable():
#     """使用PyInstaller打包为exe"""
#     try:
#         # 安装PyInstaller
#         subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
        
#         # 打包命令
#         cmd = [
#             'pyinstaller',
#             '--onefile',           # 单文件
#             '--windowed',          # 无控制台窗口
#             '--name=SimpleDiary',  # 程序名称
#             '--icon=diary_icon.ico', # 图标（需要提前准备）
#             '--add-data=diary_icon.ico;.', # 包含图标文件
#             'diary_app.py'
#         ]
        
#         subprocess.check_call(cmd)
#         print("打包完成！可执行文件在 dist 目录中")
        
#     except Exception as e:
#         print(f"打包失败: {e}")

# if __name__ == "__main__":
#     build_executable()





import os
import subprocess
import sys

def build_executable():
    """使用PyInstaller打包为exe"""
    try:
        print("正在安装PyInstaller...")
        # 使用uv安装PyInstaller
        subprocess.check_call(['uv', 'add', 'pyinstaller'])
        
        print("正在打包为可执行文件...")
        # 打包命令 - 针对uv环境调整
        cmd = [
            'uv', 'run', 'pyinstaller',
            '--onefile',           # 单文件
            '--windowed',          # 无控制台窗口
            '--name=SimpleDiary',  # 程序名称
            '--add-data', f'{get_icon_path()};.',  # 包含图标文件
            'diary_app.py'
        ]
        
        # 如果有图标文件，添加图标参数
        icon_path = get_icon_path()
        if os.path.exists(icon_path):
            cmd.extend(['--icon', icon_path])
        
        subprocess.check_call(cmd)
        print("✓ 打包完成！可执行文件在 dist 目录中")
        
    except Exception as e:
        print(f"✗ 打包失败: {e}")
        print("\n尝试备选打包方案...")
        alternative_build()

def get_icon_path():
    """获取图标文件路径"""
    # 首先检查当前目录
    if os.path.exists('diary_icon.ico'):
        return 'diary_icon.ico'
    
    # 检查AppData目录
    app_data = os.path.join(os.getenv('APPDATA'), 'SimpleDiary')
    icon_path = os.path.join(app_data, 'diary_icon.ico')
    if os.path.exists(icon_path):
        return icon_path
    
    return None

def alternative_build():
    """备选打包方案"""
    try:
        print("尝试备选打包方案...")
        
        # 使用uv直接运行pyinstaller
        cmd = [
            'uv', 'run', 'pyinstaller',
            '--onefile',
            '--windowed',
            '--name=SimpleDiary',
            '--clean',  # 清理缓存
            'diary_app.py'
        ]
        
        subprocess.check_call(cmd)
        print("✓ 备选方案打包成功！")
        
    except Exception as e:
        print(f"✗ 备选方案也失败了: {e}")
        print("\n请尝试手动打包：")
        print("1. uv add pyinstaller")
        print("2. uv run pyinstaller --onefile --windowed --name=SimpleDiary diary_app.py")

def create_icon_if_missing():
    """如果图标文件不存在，创建一个"""
    icon_path = 'diary_icon.ico'
    if not os.path.exists(icon_path):
        print("创建默认图标文件...")
        try:
            from PIL import Image, ImageDraw
            # 创建一个简单的图标
            image = Image.new('RGB', (64, 64), color='white')
            draw = ImageDraw.Draw(image)
            draw.rectangle([16, 16, 48, 48], outline='black', fill='lightblue')
            draw.rectangle([20, 20, 44, 44], outline='black', fill='white')
            image.save(icon_path, format='ICO', sizes=[(64, 64)])
            print("✓ 默认图标创建成功")
        except Exception as e:
            print(f"图标创建失败: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("简易日记本 - 打包程序")
    print("=" * 50)
    
    # 确保图标文件存在
    create_icon_if_missing()
    
    # 开始打包
    build_executable()