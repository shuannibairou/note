# 简易日记本 (Simple Diary)

一个轻量级的桌面日记应用，支持快捷键唤出、系统托盘运行和开机自启动。

## 功能特点

✨ **核心功能**
- 📝 简洁的文本编辑界面
- ⚡ 快捷键快速唤出 (Ctrl+Alt+D)
- 🗂️ 所有日记保存在单个文本文件中
- 🕒 自动添加日期时间戳

🎯 **便捷操作**
- 🖥️ 系统托盘运行，不占用任务栏
- 🚀 开机自动启动
- 💾 多种保存方式：Ctrl+Enter、保存按钮
- 📁 日记文件保存在桌面，方便查看

🔧 **技术特性**
- 体积小巧，资源占用低
- 图形化界面，操作简单
- 支持中文字符
- 跨平台兼容（Windows）

## 安装方法

### 方式一：使用 UV 包管理器（推荐）

1. **安装 UV**（如果尚未安装）：
   ```bash
   # Windows PowerShell
   irm https://astral.sh/uv/install.ps1 | iex
   
   # 或者使用 pip
   pip install uv
   ```

2. **克隆或下载项目文件**到本地目录

3. **安装依赖**：
   ```bash
   uv run install.py
   ```
   或者手动安装：
   ```bash
   uv add pystray pynput pillow
   ```

### 方式二：直接运行源代码

1. **安装 Python 依赖**：
   ```bash
   pip install pystray pynput pillow
   ```

2. **运行程序**：
   ```bash
   python diary_app.py
   ```

### 方式三：使用打包版（免安装）

直接运行 `dist/SimpleDiary.exe` 即可使用。

## 使用方法

### 启动程序
```bash
# 开发模式
uv run diary_app.py

# 或直接运行
python diary_app.py

# 打包版
.\dist\SimpleDiary.exe
```

### 基本操作
1. **唤出窗口**：按 `Ctrl + Alt + D` 快捷键
2. **输入日记**：在文本框中编写内容
3. **保存日记**：
   - 按 `Ctrl + Enter`
   - 点击"保存并隐藏"按钮
   - 点击"仅保存"按钮
4. **隐藏窗口**：保存后自动隐藏，或直接关闭窗口
5. **退出程序**：右键点击系统托盘图标选择"退出"

### 文件位置
- **日记文件**：`桌面\我的日记.txt`
- **程序配置**：`%APPDATA%\SimpleDiary\settings.json`
- **日志文件**：程序运行日志保存在应用数据目录

## 日记文件格式

日记以纯文本格式保存，自动添加时间戳：
```
=== 2024-01-15 14:30:25 ===
今天是个好天气，完成了这个日记本项目！
==================================================
```

## 开发相关

### 项目结构
```
simple-diary/
├── diary_app.py          # 主程序
├── install.py            # 安装脚本
├── build_exe.py          # 打包脚本
├── simple_build.py       # 简化打包脚本
├── manual_install.py     # 手动安装脚本
├── run_diary.bat         # Windows运行脚本
├── pyproject.toml        # 项目配置
└── dist/
    └── SimpleDiary.exe   # 打包后的可执行文件
```

### 打包为可执行文件
```bash
# 使用打包脚本
uv run build_exe.py

# 或简化打包
uv run simple_build.py

# 手动打包
uv add pyinstaller
uv run pyinstaller --onefile --windowed --name=SimpleDiary diary_app.py
```

### 依赖包
- `pystray` - 系统托盘支持
- `pynput` - 全局快捷键监听
- `Pillow` - 图像处理（图标生成）
- `tkinter` - 图形界面（Python内置）

## 常见问题

### Q: 程序启动后看不到窗口？
A: 程序启动后默认隐藏在系统托盘，按 `Ctrl+Alt+D` 或点击托盘图标唤出窗口。

### Q: 日记文件在哪里？
A: 日记文件保存在桌面的 `我的日记.txt` 文件中。

### Q: 如何关闭开机自启动？
A: 删除注册表路径：`HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run\SimpleDiary`

### Q: 快捷键冲突怎么办？
A: 可以在代码中修改 `settings.json` 文件中的 `hotkey` 设置。

### Q: 程序无法启动？
A: 确保已安装所有依赖包，或尝试使用打包版可执行文件。

## 技术说明

- **开发语言**: Python 3.6+
- **GUI框架**: Tkinter
- **系统要求**: Windows 7/10/11
- **架构**: 单文件可执行文件

## 许可证

MIT License - 可自由使用、修改和分发。

## 更新日志

### v1.0.0
- ✅ 基础日记功能
- ✅ 系统托盘支持
- ✅ 全局快捷键
- ✅ 开机自启动
- ✅ 可执行文件打包

---

**开发者**: [fengshiwei]  
