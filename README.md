# 🌊 Miaoyuan CLI

> 青蓝色主题的 Python 交互式命令行助手 —— 集实用工具、趣味功能、待办管理于一体。

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Rich](https://img.shields.io/badge/Rich-Terminal%20UI-cyan.svg)](https://github.com/Textualize/rich)

## ✨ 功能特性

| 类别 | 命令 | 说明 |
|------|------|------|
| **基础** | `hello` | 打招呼 |
| | `time` / `date` | 显示当前时间/日期 |
| | `about` | 关于信息 |
| **趣味** | `joke` | 随机笑话 |
| | `fortune` | 运势占卜 |
| | `poem` | 随机诗句 |
| | `rainbow` | 彩虹特效 |
| | `matrix` | 黑客帝国数字雨 |
| **工具** | `calc <表达式>` | 科学计算器 |
| | `roll [NdN]` | 掷骰子（如 `2d6`） |
| | `choice A B C` | 随机选择 |
| | `countdown <秒>` | 倒计时 |
| | `weather` | 模拟天气 |
| | `color` | 青蓝色系色卡展示 |
| **效率** | `todo add/list/done/del` | 待办事项管理 |
| | `echo <文本>` | 回显文本 |
| | `history` | 命令历史 |
| | `whoami` | 显示用户名 |
| | `clear` | 清屏 |

## 🚀 快速开始

### 环境要求

- Python 3.7 或更高版本
- 自动安装 `rich` 依赖（首次运行时会自动处理）

### 方式一：直接运行

```bash
python miaoyuan.py
```

### 方式二：命令行启动

**Windows (CMD):** 将项目目录加入 PATH，然后：
```bash
miaocli.cmd
```

**Windows (PowerShell):** 在 PowerShell 中执行：
```powershell
. .\miaocli.ps1
miaocli
```

### 方式三：pip 安装

```bash
pip install .
# 安装后全局可用
miaoyuan
```

### 方式四：虚拟环境安装

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install .
miaoyuan
```

## 🎨 配色主题

采用 8 级青蓝色渐变配色方案：

```
bright_cyan → deep_sky_blue1 → cyan → turquoise2
   → bright_blue → steel_blue1 → dodger_blue2 → sky_blue1
```

## 📦 项目结构

```
miaoyuan-github/
├── miaoyuan.py          # 主程序（794 行）
├── miaocli.cmd          # Windows CMD 启动器
├── miaocli.ps1          # PowerShell 启动器
├── setup.py             # pip 安装配置
├── requirements.txt     # 依赖清单
├── LICENSE              # MIT 许可证
├── .gitignore           # Git 忽略规则
└── README.md            # 项目说明
```

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件。
