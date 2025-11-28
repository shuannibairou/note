import tkinter as tk
from tkinter import messagebox, scrolledtext
import os
import json
import sys
import pystray
from pynput import keyboard
from PIL import Image, ImageDraw
import winreg
import threading
from datetime import datetime

class DiaryApp:
    def __init__(self):
        self.root = None
        self.text_area = None
        self.tray_icon = None
        self.hotkey_listener = None
        self.setup_directories()
        self.load_settings()
        self.create_gui()
        self.setup_tray_icon()
        self.setup_hotkey()
        self.set_autostart()
        
    def setup_directories(self):
        """创建必要的目录"""
        self.app_data = os.path.join(os.getenv('APPDATA'), 'SimpleDiary')
        if not os.path.exists(self.app_data):
            os.makedirs(self.app_data)
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        self.diary_file = os.path.join(desktop, '我的日记.txt')   
        self.settings_file = os.path.join(self.app_data, 'settings.json')
        
    def load_settings(self):
        """加载设置"""
        default_settings = {
            'hotkey': '<ctrl>+<alt>+d',
            'window_width': 500,
            'window_height': 400
        }
        
        if os.path.exists(self.settings_file):
            try:
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    self.settings = json.load(f)
            except:
                self.settings = default_settings
        else:
            self.settings = default_settings
            self.save_settings()
            
    def save_settings(self):
        """保存设置"""
        with open(self.settings_file, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, ensure_ascii=False, indent=2)
            
    def create_gui(self):
        """创建图形界面"""
        self.root = tk.Tk()
        self.root.title("简易日记本")
        self.root.geometry(f"{self.settings['window_width']}x{self.settings['window_height']}")
        self.root.resizable(True, True)
        
        # 设置窗口图标
        try:
            self.root.iconbitmap(self.get_icon_path())
        except:
            pass
        
        # 创建文本区域
        self.text_area = scrolledtext.ScrolledText(
            self.root, 
            wrap=tk.WORD,
            font=("微软雅黑", 11),
            padx=10,
            pady=10
        )
        self.text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 绑定回车键保存（但不换行）
        self.text_area.bind('<Control-Return>', lambda e: self.save_and_hide())
        self.text_area.bind('<KeyPress>', self.on_key_press)
        
        # 创建按钮框架
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # 保存按钮
        save_btn = tk.Button(
            button_frame,
            text="保存并隐藏 (Ctrl+Enter)",
            command=self.save_and_hide,
            bg="#4CAF50",
            fg="white",
            font=("微软雅黑", 10)
        )
        save_btn.pack(side=tk.RIGHT, padx=5)
        
        # 仅保存按钮
        save_only_btn = tk.Button(
            button_frame,
            text="仅保存",
            command=self.save_only,
            bg="#2196F3",
            fg="white",
            font=("微软雅黑", 10)
        )
        save_only_btn.pack(side=tk.RIGHT, padx=5)
        
        # 隐藏窗口时不关闭程序
        self.root.protocol('WM_DELETE_WINDOW', self.hide_window)
        
    def on_key_press(self, event):
        """处理按键事件"""
        # 拦截回车键，改为Ctrl+Enter保存
        if event.keysym == "Return" and event.state == 4:  # Ctrl+Enter
            self.save_and_hide()
            return "break"
        return True
        
    def get_icon_path(self):
        """获取或创建图标文件"""
        icon_path = os.path.join(self.app_data, 'diary_icon.ico')
        if not os.path.exists(icon_path):
            self.create_icon_file(icon_path)
        return icon_path
        
    # def create_icon_file(self, path):
    #     """创建程序图标"""
    #     try:
    #         # 创建一个简单的图标
    #         image = Image.new('RGB', (64, 64), color='white')
    #         draw = ImageDraw.Draw(image)
    #         draw.rectangle([16, 16, 48, 48], outline='black', fill='lightblue')
    #         draw.rectangle([20, 20, 44, 44], outline='black', fill='white')
    #         image.save(path, format='ICO', sizes=[(64, 64)])
    #     except Exception as e:
    #         print(f"创建图标失败: {e}")
    def create_icon_file(self, path):
        """创建程序图标"""
        try:
            # 创建一个简单的图标
            image = Image.new('RGB', (64, 64), color='white')
            draw = ImageDraw.Draw(image)
            draw.rectangle([16, 16, 48, 48], outline='black', fill='lightblue')
            draw.rectangle([20, 20, 44, 44], outline='black', fill='white')
            
            # 修复：确保目录存在
            os.makedirs(os.path.dirname(path), exist_ok=True)
            image.save(path, format='ICO', sizes=[(64, 64)])
        except Exception as e:
            print(f"创建图标失败: {e}")
    # def setup_tray_icon(self):
    #     """设置系统托盘图标"""
    #     try:
    #         # 创建托盘图标
    #         image = Image.new('RGB', (64, 64), color='white')
    #         draw = ImageDraw.Draw(image)
    #         draw.rectangle([16, 16, 48, 48], outline='black', fill='lightblue')
            
    #         menu = pystray.Menu(
    #             pystray.MenuItem("显示/隐藏", self.toggle_window),
    #             pystray.MenuItem("退出", self.quit_app)
    #         )
            
    #         self.tray_icon = pystray.Icon("diary_app", image, "简易日记本", menu)
            
    #         # 在单独线程中运行托盘图标
    #         tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
    #         tray_thread.start()

            
        # except Exception as e:
        #     print(f"托盘图标设置失败: {e}")


    def setup_tray_icon(self):
        """设置系统托盘图标"""
        try:
            # 创建托盘图标
            image = Image.new('RGB', (64, 64), color='white')
            draw = ImageDraw.Draw(image)
            draw.rectangle([16, 16, 48, 48], outline='black', fill='lightblue')
            
            menu = pystray.Menu(
                pystray.MenuItem("显示/隐藏", self.toggle_window),
                pystray.MenuItem("退出", self.quit_app)
            )
            
            self.tray_icon = pystray.Icon("diary_app", image, "简易日记本", menu)
            
            # 修复：使用守护线程
            tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
            tray_thread.start()
            
        except Exception as e:
            print(f"托盘图标设置失败: {e}")
            # 修复：即使托盘失败也不影响主程序运行
            
    def setup_hotkey(self):
        """设置全局快捷键"""
        try:
            self.hotkey_listener = keyboard.GlobalHotKeys({
                self.settings['hotkey']: self.toggle_window
            })
            self.hotkey_listener.start()
        except Exception as e:
            print(f"快捷键设置失败: {e}")
            
    # def set_autostart(self):
    #     """设置开机自启动"""
    #     try:
    #         key = winreg.HKEY_CURRENT_USER
    #         subkey = r"Software\Microsoft\Windows\CurrentVersion\Run"
            
    #         with winreg.OpenKey(key, subkey, 0, winreg.KEY_SET_VALUE) as reg_key:
    #             # 获取当前可执行文件路径
    #             if getattr(sys, 'frozen', False):
    #                 # 打包后的exe文件路径
    #                 exe_path = sys.executable
    #             else:
    #                 # 开发时的Python脚本路径
    #                 exe_path = f'"{sys.executable}" "{os.path.abspath(__file__)}"'
                
    #             winreg.SetValueEx(reg_key, "SimpleDiary", 0, winreg.REG_SZ, exe_path)
                
    #     except Exception as e:
    #         print(f"开机自启动设置失败: {e}")
    def set_autostart(self):
        """设置开机自启动"""
        try:
            key = winreg.HKEY_CURRENT_USER
            subkey = r"Software\Microsoft\Windows\CurrentVersion\Run"
            
            with winreg.OpenKey(key, subkey, 0, winreg.KEY_SET_VALUE) as reg_key:
                # 获取当前可执行文件路径
                if getattr(sys, 'frozen', False):
                    # 打包后的exe文件路径
                    exe_path = sys.executable
                else:
                    # 开发时的Python脚本路径 - 修复：使用绝对路径
                    exe_path = f'"{sys.executable}" "{os.path.abspath(__file__)}"'
                
                # 修复：检查路径是否存在
                if not os.path.exists(exe_path.split('"')[1] if '"' in exe_path else exe_path):
                    print(f"警告：启动路径不存在: {exe_path}")
                    return
                    
                winreg.SetValueEx(reg_key, "SimpleDiary", 0, winreg.REG_SZ, exe_path)
                print("✓ 开机自启动设置成功")
                
        except Exception as e:
            print(f"开机自启动设置失败: {e}")
            
    def toggle_window(self):
        """切换窗口显示/隐藏"""
        if self.root.state() == 'withdrawn' or not self.root.winfo_viewable():
            self.show_window()
        else:
            self.hide_window()
            
    def show_window(self):
        """显示窗口"""
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
        self.text_area.focus()
        
    def hide_window(self):
        """隐藏窗口"""
        self.root.withdraw()
        
    def save_and_hide(self):
        """保存并隐藏窗口"""
        if self.save_diary():
            self.hide_window()
            
    def save_only(self):
        """仅保存不隐藏"""
        self.save_diary()
        
    # def save_diary(self):
    #     """保存日记内容"""
    #     content = self.text_area.get('1.0', tk.END).strip()
    #     if not content:
    #         messagebox.showwarning("警告", "请输入日记内容！")
    #         return False
            
    #     try:
    #         # 获取当前时间
    #         current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
    #         # 写入文件
    #         with open(self.diary_file, 'a', encoding='utf-8') as f:
    #             f.write(f"\n=== {current_time} ===\n")
    #             f.write(content + "\n")
    #             f.write("=" * 50 + "\n")
                
    #         # 清空文本框
    #         self.text_area.delete('1.0', tk.END)
            
    #         messagebox.showinfo("成功", "日记保存成功！")
    #         return True
            
    #     except Exception as e:
    #         messagebox.showerror("错误", f"保存失败: {e}")
    #         return False
    def save_diary(self):
        """保存日记内容"""
        content = self.text_area.get('1.0', tk.END).strip()
        if not content:
            messagebox.showwarning("警告", "请输入日记内容！")
            return False
            
        try:
            # 获取当前时间
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # 修复：确保文件编码正确，使用追加模式
            with open(self.diary_file, 'a', encoding='utf-8') as f:
                f.write(f"\n=== {current_time} ===\n")
                f.write(content + "\n")
                f.write("=" * 50 + "\n")
                
            # 清空文本框
            self.text_area.delete('1.0', tk.END)
            
            messagebox.showinfo("成功", "日记保存成功！")
            return True
            
        except Exception as e:
            messagebox.showerror("错误", f"保存失败: {e}")
            return False

    def quit_app(self):
        """退出程序"""
        if self.tray_icon:
            self.tray_icon.stop()
        if self.hotkey_listener:
            self.hotkey_listener.stop()
        self.root.quit()
        self.root.destroy()
        
    def run(self):
        """运行程序"""
        # 启动时隐藏窗口
        self.hide_window()
        self.root.mainloop()

def main():
    """主函数"""
    try:
        app = DiaryApp()
        app.run()
    except Exception as e:
        messagebox.showerror("错误", f"程序启动失败: {e}")

if __name__ == "__main__":
    main()