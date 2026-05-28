#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Miaoyuan CLI - 苗远命令行助手"""

import sys
import os
import random
import time
import datetime
import getpass

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.prompt import Prompt, IntPrompt
    from rich.table import Table
    from rich.align import Align
    from rich.live import Live
    from rich.layout import Layout
    from rich.progress import Progress, BarColumn, TextColumn, TimeElapsedColumn
    from rich import box
    from rich.columns import Columns
except ImportError:
    print("正在安装依赖...")
    os.system(f"{sys.executable} -m pip install rich -q")
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.prompt import Prompt, IntPrompt
    from rich.table import Table
    from rich.align import Align
    from rich.live import Live
    from rich.layout import Layout
    from rich.progress import Progress, BarColumn, TextColumn, TimeElapsedColumn
    from rich import box
    from rich.columns import Columns

console = Console()

# ===== 青蓝色系配色 =====
C1 = "bright_cyan"
C2 = "deep_sky_blue1"
C3 = "cyan"
C4 = "turquoise2"
C5 = "bright_blue"
C6 = "steel_blue1"
C7 = "dodger_blue2"
C8 = "sky_blue1"

CYAN_COLORS = [C1, C2, C3, C4, C5, C6, C7, C8]
ALL_CYAN = [C1, C2, C3, C4, C5, C6, C7, C8, "cyan", "bright_cyan", "blue", "bright_blue", 
            "deep_sky_blue1", "turquoise2", "steel_blue1", "dodger_blue2"]

BORDER = "bright_cyan"
DIM = "dim cyan"
ACCENT = "bright_cyan"
TITLE_COLOR = "turquoise2"

# 命令历史
cmd_history = []

# 待办列表
todo_list = []


def cyan_text(text):
    """生成青蓝色渐变文字"""
    result = Text()
    for i, char in enumerate(text):
        color = CYAN_COLORS[i % len(CYAN_COLORS)]
        result.append(char, style=color)
    return result


def show_banner():
    """显示启动横幅"""
    console.clear()
    banner_lines = [
        r"  ███╗   ███╗██╗ █████╗  ██████╗     ██████╗██╗     ██╗   ⚡",
        r"  ████╗ ████║██║██╔══██╗██╔═══██╗   ██╔════╝██║     ██║   ⚡",
        r"  ██╔████╔██║██║███████║██║   ██║   ██║     ██║     ██║   ⚡",
        r"  ██║╚██╔╝██║██║██╔══██║██║   ██║   ██║     ██║     ██║   ⚡",
        r"  ██║ ╚═╝ ██║██║██║  ██║╚██████╔╝   ╚██████╗███████╗██║   ⚡",
        r"  ╚═╝     ╚═╝╚═╝╚═╝  ╚═╝ ╚═════╝     ╚═════╝╚══════╝╚═╝   ⚡",
    ]

    for line in banner_lines:
        console.print(cyan_text(line))
        time.sleep(0.02)

    console.print()
    tagline = "苗远命令行助手 v2.0"
    console.print(cyan_text(tagline), justify="center")
    console.print()
    console.print(Align.center(Text("输入 help 查看可用命令，输入 quit 退出", style=DIM)))


def show_help():
    """显示帮助信息"""
    table = Table(title=cyan_text("可用命令"), box=box.ROUNDED, border_style=BORDER,
                  title_justify="center")
    table.add_column("命令", style=f"bold {ACCENT}", width=22)
    table.add_column("说明", style=C3, width=50)

    table.add_row("hello", "打个招呼")
    table.add_row("time / date", "显示当前时间、日期")
    table.add_row("joke", "讲个程序员笑话")
    table.add_row("fortune", "今日运势占卜")
    table.add_row("poem", "随机一首古诗词")
    table.add_row("calc [表达式]", "简单计算器，如 calc 3+5*2")
    table.add_row("roll [n]d[m]", "掷骰子，如 roll 3d6 或 roll 20")
    table.add_row("choice 选项1 选项2 ...", "帮你做选择")
    table.add_row("countdown [秒]", "倒计时，如 countdown 10")
    table.add_row("todo [add/list/done/del]", "简易待办事项管理")
    table.add_row("echo [文字]", "青蓝色回显文字")
    table.add_row("rainbow [文字]", "渐变彩色文字")
    table.add_row("weather", "假装查天气（趣味版）")
    table.add_row("color [颜色]", "颜色预览，如 color blue")
    table.add_row("matrix", "洋流数字雨效果 (Ctrl+C 停止)")
    table.add_row("whoami", "你是谁？")
    table.add_row("history", "查看命令历史")
    table.add_row("about", "关于 Miaoyuan CLI")
    table.add_row("clear", "清屏")
    table.add_row("quit / exit", "退出程序")

    console.print()
    console.print(Panel(table, border_style=C4))


def say_hello():
    """打招呼"""
    greetings = [
        "你好呀！今天过得怎么样？",
        "Hi！有什么可以帮你的？",
        "嗨！欢迎来到苗远的世界~",
        "Hello！愿代码与你同在。",
        "哟！又见面了，今天想聊点什么？",
        "嘿，来啦！要来杯虚拟咖啡吗？",
    ]
    msg = random.choice(greetings)
    panel = Panel(
        Align.center(cyan_text(msg)),
        border_style=BORDER,
        box=box.DOUBLE,
        title=f"[bold {TITLE_COLOR}]Miaoyuan CLI[/bold {TITLE_COLOR}]",
        title_align="left",
    )
    console.print()
    console.print(panel)


def show_time():
    """显示时间"""
    now = datetime.datetime.now()
    weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    wd = weekdays[now.weekday()]

    time_str = f"{now.year}年{now.month}月{now.day}日  {wd}\n\n{now.strftime('%H:%M:%S')}"
    panel = Panel(
        Align.center(Text(time_str, style=f"bold {C2}")),
        border_style=C4,
        box=box.ROUNDED,
        title=f"[bold {ACCENT}]当前时间[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def tell_joke():
    """讲笑话"""
    jokes = [
        "程序员最怕什么？\n—— 怕自己的代码自己电脑上能跑，别人电脑上跑不了。",
        "为什么程序员喜欢深色主题？\n—— 因为光会吸引 bug。",
        "SQL 语句走进酒吧，看到两张表：\n—— 「可以 join 你们吗？」",
        "如何激怒程序员？\n—— 说：「这个需求很简单。」",
        "产品经理：这个功能很简单吧？\n程序员：嗯，就像把大象放进冰箱。",
        "bug 的定义：\n—— 程序以程序员的荣耀意外执行出的功能。",
        "程序员最讨厌康熙的哪个儿子？\n—— 胤禩，因为他是八阿哥(bug)。",
        "一个程序员在海边，看到了海市蜃楼。\n朋友问：好看吗？\n程序员：还行，但渲染有点慢。",
    ]
    joke = random.choice(jokes)
    panel = Panel(
        Text(joke, style=C3),
        border_style=C4,
        box=box.ROUNDED,
        title=f"[bold {ACCENT}]笑 话[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def tell_fortune():
    """今日运势"""
    fortunes = [
        ("大吉", "今天写代码不会出 bug！适合重构和提交 PR。", C2),
        ("大吉", "灵感爆棚的一天，想到什么就去做吧！", C2),
        ("吉", "运势不错，适合学习新技术，可能会有意外收获。", C3),
        ("吉", "小幸运在路上，保持好心情就能遇到它。", C3),
        ("中吉", "平平淡淡才是真。今天适合修 bug 和写文档。", C4),
        ("小吉", "小有波折但总体向好。debug 的时候多喝热水。", C5),
        ("末吉", "今天可能会遇到挑战，但你能解决它们！", C6),
    ]

    level, advice, color = random.choice(fortunes)

    text = Text()
    text.append("今日运势：", style=DIM)
    text.append(f"{level}\n\n", style=f"bold {color}")
    text.append(advice, style=C3)

    # 生成幸运数字
    lucky_num = random.randint(1, 99)
    text.append(f"\n\n幸运数字：", style=DIM)
    text.append(f"{lucky_num}", style=f"bold {C2}")

    panel = Panel(
        Align.center(text),
        border_style=C4,
        box=box.DOUBLE,
        title=f"[bold {ACCENT}]今 日 运 势[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def show_poem():
    """随机诗词"""
    poems = [
        ("静夜思", "李白", "床前明月光，疑是地上霜。\n举头望明月，低头思故乡。"),
        ("登鹳雀楼", "王之涣", "白日依山尽，黄河入海流。\n欲穷千里目，更上一层楼。"),
        ("春晓", "孟浩然", "春眠不觉晓，处处闻啼鸟。\n夜来风雨声，花落知多少。"),
        ("江雪", "柳宗元", "千山鸟飞绝，万径人踪灭。\n孤舟蓑笠翁，独钓寒江雪。"),
        ("望庐山瀑布", "李白", "日照香炉生紫烟，遥看瀑布挂前川。\n飞流直下三千尺，疑是银河落九天。"),
        ("绝句", "杜甫", "两个黄鹂鸣翠柳，一行白鹭上青天。\n窗含西岭千秋雪，门泊东吴万里船。"),
        ("枫桥夜泊", "张继", "月落乌啼霜满天，江枫渔火对愁眠。\n姑苏城外寒山寺，夜半钟声到客船。"),
        ("题西林壁", "苏轼", "横看成岭侧成峰，远近高低各不同。\n不识庐山真面目，只缘身在此山中。"),
        ("山行", "杜牧", "远上寒山石径斜，白云深处有人家。\n停车坐爱枫林晚，霜叶红于二月花。"),
        ("凉州词", "王之涣", "黄河远上白云间，一片孤城万仞山。\n羌笛何须怨杨柳，春风不度玉门关。"),
    ]

    title, author, content = random.choice(poems)

    text = Text()
    text.append(f"《{title}》\n", style=f"bold {C2}")
    text.append(f"—— {author}\n\n", style=DIM)
    text.append(content, style=C3)

    panel = Panel(
        Align.center(text),
        border_style=C4,
        box=box.ROUNDED,
        title=f"[bold {ACCENT}]诗 词[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def do_calc(expr):
    """简单计算器"""
    try:
        allowed = set("0123456789+-*/().% ^")
        # 替换 ^ 为 **
        expr_clean = expr.replace("^", "**")
        if not all(c in allowed for c in expr):
            console.print(Panel("只支持基本算术运算 (+, -, *, /, %, ^, 括号)",
                                border_style="red", box=box.ROUNDED))
            return
        result = eval(expr_clean)
        text = Text()
        text.append(f"{expr}  =  ", style=DIM)
        text.append(f"{result}", style=f"bold {C2}")
        panel = Panel(
            Align.center(text),
            border_style=C5,
            box=box.ROUNDED,
            title=f"[bold {ACCENT}]计 算 结 果[/bold {ACCENT}]",
        )
        console.print()
        console.print(panel)
    except Exception:
        console.print(Panel("计算错误，请检查表达式", border_style="red", box=box.ROUNDED))


def do_roll(args):
    """掷骰子"""
    import re
    match = re.match(r'^(\d+)[dD](\d+)$', args)
    if match:
        count, sides = int(match.group(1)), int(match.group(2))
        count = min(count, 100)
        sides = min(sides, 1000)
    else:
        try:
            count, sides = 1, int(args)
        except ValueError:
            console.print(Panel("格式: roll [数量]d[面数]  如 roll 3d6 或 roll 20",
                                border_style=C4, box=box.ROUNDED))
            return

    rolls = [random.randint(1, sides) for _ in range(count)]
    total = sum(rolls)

    text = Text()
    text.append(f"掷 {count} 个 {sides} 面骰子\n\n", style=DIM)
    if count <= 10:
        text.append("结果: ", style=DIM)
        text.append("  ".join(str(r) for r in rolls), style=f"bold {C2}")
        text.append(f"\n\n合计: ", style=DIM)
        text.append(f"{total}", style=f"bold {ACCENT}")
    else:
        text.append(f"合计: ", style=DIM)
        text.append(f"{total}", style=f"bold {C2}")

    panel = Panel(
        Align.center(text),
        border_style=C4,
        box=box.ROUNDED,
        title=f"[bold {ACCENT}]掷 骰 子[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def do_choice(args):
    """帮你选"""
    options = [o.strip() for o in args.split() if o.strip()]
    if len(options) < 2:
        console.print(Panel("请至少提供 2 个选项，用空格分隔  如: choice 吃饭 睡觉 写代码",
                            border_style=C4, box=box.ROUNDED))
        return

    # 动画效果
    with Live(Text("正在帮你做选择...", style=C3), refresh_per_second=15, transient=True) as live:
        for i in range(8):
            idx = i % len(options)
            live.update(Text(f"正在考虑: {options[idx]}", style=C3))
            time.sleep(0.08)

    result = random.choice(options)

    text = Text()
    text.append("选项: ", style=DIM)
    text.append("  |  ".join(options), style=C4)
    text.append(f"\n\n我帮你选: ", style=DIM)
    text.append(f"{result}", style=f"bold {C2}")

    panel = Panel(
        Align.center(text),
        border_style=C4,
        box=box.ROUNDED,
        title=f"[bold {ACCENT}]帮 你 选[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def do_countdown(args):
    """倒计时"""
    try:
        seconds = int(args)
        seconds = min(seconds, 300)
        if seconds <= 0:
            raise ValueError
    except ValueError:
        console.print(Panel("请输入正整数秒数，如 countdown 10", border_style=C4, box=box.ROUNDED))
        return

    console.print()
    with Progress(
        TextColumn(f"[{ACCENT}]倒计时", justify="right"),
        BarColumn(bar_width=40, style=C6, complete_style=C2),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("", total=seconds)
        while not progress.finished:
            time.sleep(0.1)
            progress.update(task, advance=0.1)

    console.print()
    text = Text("时间到！", style=f"bold {C2}")
    for _ in range(3):
        console.print(Align.center(text))
        time.sleep(0.3)
        console.clear_live()


def handle_todo(args):
    """待办管理"""
    parts = args.split(maxsplit=1)
    action = parts[0].lower() if parts else "list"
    rest = parts[1] if len(parts) > 1 else ""

    if action == "add" and rest:
        todo_list.append({"task": rest, "done": False})
        console.print(Panel(f"已添加: {rest}", border_style=C4, box=box.ROUNDED,
                            title=f"[bold {ACCENT}]待 办[/bold {ACCENT}]"))

    elif action == "list" or (action == "" and not rest):
        if not todo_list:
            console.print(Panel("待办列表为空~", border_style=C4, box=box.ROUNDED,
                                title=f"[bold {ACCENT}]待办列表[/bold {ACCENT}]"))
            return

        text = Text()
        for i, item in enumerate(todo_list):
            mark = "[✓]" if item["done"] else "[ ]"
            style = DIM if item["done"] else C3
            text.append(f"  {i+1}. {mark} {item['task']}\n", style=style)

        panel = Panel(text, border_style=C4, box=box.ROUNDED,
                      title=f"[bold {ACCENT}]待办列表 ({sum(1 for t in todo_list if t['done'])}/{len(todo_list)})[/bold {ACCENT}]")
        console.print()
        console.print(panel)

    elif action == "done" and rest:
        try:
            idx = int(rest) - 1
            if 0 <= idx < len(todo_list):
                todo_list[idx]["done"] = True
                console.print(Panel(f"已完成: {todo_list[idx]['task']}", border_style=C4,
                                    box=box.ROUNDED, title=f"[bold {ACCENT}]待 办[/bold {ACCENT}]"))
            else:
                console.print(Panel("序号无效", border_style="red", box=box.ROUNDED))
        except ValueError:
            console.print(Panel("请输入有效序号，如 todo done 1", border_style=C4, box=box.ROUNDED))

    elif action == "del" and rest:
        try:
            idx = int(rest) - 1
            if 0 <= idx < len(todo_list):
                removed = todo_list.pop(idx)
                console.print(Panel(f"已删除: {removed['task']}", border_style=C4,
                                    box=box.ROUNDED, title=f"[bold {ACCENT}]待 办[/bold {ACCENT}]"))
            else:
                console.print(Panel("序号无效", border_style="red", box=box.ROUNDED))
        except ValueError:
            console.print(Panel("请输入有效序号，如 todo del 1", border_style=C4, box=box.ROUNDED))

    else:
        console.print(Panel("用法: todo add/list/done/del\n  todo add 买咖啡\n  todo list\n  todo done 1\n  todo del 2",
                            border_style=C4, box=box.ROUNDED,
                            title=f"[bold {ACCENT}]待办帮助[/bold {ACCENT}]"))


def do_echo(msg):
    """回显"""
    console.print()
    console.print(Panel(
        Align.center(cyan_text(msg)),
        border_style=C4,
        box=box.DOUBLE,
    ))


def do_rainbow(msg):
    """彩虹文字"""
    rainbow_colors = ["bright_cyan", "cyan", "turquoise2", "deep_sky_blue1", "bright_blue",
                      "sky_blue1", "dodger_blue2", "steel_blue1", "royal_blue1", "cornflower_blue"]
    result = Text()
    for i, char in enumerate(msg):
        color = rainbow_colors[i % len(rainbow_colors)]
        result.append(char, style=color)
    console.print()
    console.print(Panel(
        Align.center(result),
        border_style=C4,
        box=box.DOUBLE,
    ))


def show_weather():
    """趣味天气"""
    conditions = [
        ("☁  多云转晴", "温度 22°C ~ 28°C", "空气质量 优  AQI 42"),
        ("☀  晴", "温度 25°C ~ 33°C", "空气质量 良  AQI 68"),
        ("🌧  小雨转阴", "温度 18°C ~ 24°C", "空气质量 优  AQI 35"),
        ("⛈  雷阵雨", "温度 20°C ~ 26°C", "空气质量 优  AQI 28"),
        ("🌤  晴间多云", "温度 23°C ~ 30°C", "空气质量 良  AQI 55"),
        ("🌬  大风", "温度 15°C ~ 22°C", "空气质量 优  AQI 30"),
    ]

    cond, temp, air = random.choice(conditions)

    text = Text()
    text.append("苗远天气预报\n\n", style=f"bold {C2}")
    text.append(f"{cond}\n", style=f"bold {C3}")
    text.append(f"{temp}\n", style=C4)
    text.append(f"{air}\n\n", style=DIM)
    text.append("（仅供娱乐，请以实际天气为准）", style=DIM)

    panel = Panel(
        Align.center(text),
        border_style=C4,
        box=box.ROUNDED,
        title=f"[bold {ACCENT}]天 气 预 报[/bold {ACCENT}]",
    )
    console.print()
    console.print(panel)


def show_color(args):
    """颜色预览"""
    available = {
        "cyan": "cyan", "blue": "blue", "bright_cyan": "bright_cyan",
        "bright_blue": "bright_blue", "turquoise2": "turquoise2",
        "deep_sky_blue1": "deep_sky_blue1", "steel_blue1": "steel_blue1",
        "dodger_blue2": "dodger_blue2", "sky_blue1": "sky_blue1",
        "green": "green", "bright_green": "bright_green",
        "yellow": "yellow", "bright_yellow": "bright_yellow",
        "red": "red", "bright_red": "bright_red",
        "magenta": "magenta", "bright_magenta": "bright_magenta",
        "white": "white", "grey": "grey",
    }

    if args.lower() in available:
        color = available[args.lower()]
        text = Text()
        text.append(f"{' ' * 30}\n", style=f"on {color}")
        text.append(f"  {args.upper()}  ", style=f"bold white on {color}")
        text.append(f"\n{' ' * 30}", style=f"on {color}")
        console.print()
        console.print(Panel(Align.center(text), border_style=color, box=box.ROUNDED,
                            title=f"[bold {ACCENT}]颜色预览: {args}[/bold {ACCENT}]"))
    else:
        console.print(Panel(f"可用颜色: {', '.join(available.keys())}",
                            border_style=C4, box=box.ROUNDED,
                            title=f"[bold {ACCENT}]颜色列表[/bold {ACCENT}]"))


def do_matrix():
    """数字雨效果"""
    import random as rnd
    import threading

    # 矩阵字符
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    width = min(console.width, 80)
    columns = [0] * width
    stop_flag = threading.Event()

    console.clear()
    console.print(Align.center(cyan_text("=== 数字雨模式 ===  (Ctrl+C 退出)")))

    try:
        while not stop_flag.is_set():
            line = ""
            for i in range(width):
                if columns[i] == 0 or rnd.random() > 0.95:
                    columns[i] = rnd.randint(3, 18)

                if columns[i] > 0:
                    c = rnd.choice(chars)
                    if columns[i] > 15:
                        line += f"[{C1}]{c}[/{C1}]"
                    elif columns[i] > 10:
                        line += f"[{C2}]{c}[/{C2}]"
                    elif columns[i] > 5:
                        line += f"[{C3}]{c}[/{C3}]"
                    else:
                        line += f"[{DIM}]{c}[/{DIM}]"
                    columns[i] -= 1
                else:
                    line += " "

            console.print(line)
            time.sleep(0.04)
    except KeyboardInterrupt:
        pass

    console.clear()


def show_whoami():
    """我是谁"""
    username = os.environ.get("USERNAME", getpass.getuser())
    hostname = os.environ.get("COMPUTERNAME", "unknown")
    now = datetime.datetime.now()

    text = Text()
    text.append("系统信息\n\n", style=f"bold {C2}")
    text.append(f"用户名:    ", style=DIM)
    text.append(f"{username}\n", style=C3)
    text.append(f"主机名:    ", style=DIM)
    text.append(f"{hostname}\n", style=C3)
    text.append(f"当前时间:  ", style=DIM)
    text.append(f"{now.strftime('%Y-%m-%d %H:%M:%S')}\n", style=C3)
    text.append(f"CLI 版本:  ", style=DIM)
    text.append(f"v2.0\n", style=C3)
    text.append(f"运行目录:  ", style=DIM)
    text.append(f"{os.getcwd()}\n", style=C4)

    panel = Panel(text, border_style=C4, box=box.ROUNDED,
                  title=f"[bold {ACCENT}]系 统 信 息[/bold {ACCENT}]")
    console.print()
    console.print(panel)


def show_history():
    """命令历史"""
    if not cmd_history:
        console.print(Panel("暂无命令历史", border_style=C4, box=box.ROUNDED))
        return

    text = Text()
    for i, cmd in enumerate(cmd_history[-20:]):
        num = i + 1
        text.append(f"  {num:>3}.  ", style=DIM)
        text.append(f"{cmd}\n", style=C3)

    panel = Panel(text, border_style=C4, box=box.ROUNDED,
                  title=f"[bold {ACCENT}]命令历史 (最近 {min(len(cmd_history), 20)} 条)[/bold {ACCENT}]")
    console.print()
    console.print(panel)


def show_about():
    """关于"""
    text = Text()
    text.append("Miaoyuan CLI  v2.0\n\n", style=f"bold {C2}")
    text.append("苗远命令行助手\n", style=C3)
    text.append("青蓝色主题 · 交互式命令行工具\n\n", style=C4)
    text.append("Made with ", style=DIM)
    text.append("Rich", style=C2)
    text.append(" + ", style=DIM)
    text.append("Python", style=C5)

    panel = Panel(Align.center(text), border_style=C4, box=box.ROUNDED)
    console.print()
    console.print(panel)


def process_command(cmd):
    """处理命令"""
    cmd = cmd.strip()

    if not cmd:
        return True

    # 记录历史
    cmd_history.append(cmd)

    parts = cmd.split(maxsplit=1)
    action = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""

    if action in ("quit", "exit"):
        bye_text = cyan_text("再见！代码无 bug，生活无烦恼 ~")
        console.print()
        console.print(Panel(Align.center(bye_text), border_style=C4, box=box.DOUBLE))
        console.print()
        return False

    elif action == "help":
        show_help()

    elif action == "hello":
        say_hello()

    elif action in ("time", "date"):
        show_time()

    elif action == "joke":
        tell_joke()

    elif action == "fortune":
        tell_fortune()

    elif action == "poem":
        show_poem()

    elif action == "calc":
        if args:
            do_calc(args)
        else:
            console.print(Panel("用法: calc [表达式]，如 calc 3+5*2",
                                border_style=C4, box=box.ROUNDED))

    elif action == "roll":
        if args:
            do_roll(args)
        else:
            console.print(Panel("用法: roll [数量]d[面数]  如 roll 3d6 或 roll 20",
                                border_style=C4, box=box.ROUNDED))

    elif action == "choice":
        if args:
            do_choice(args)
        else:
            console.print(Panel("用法: choice 选项1 选项2 ...  如 choice 吃饭 睡觉 写代码",
                                border_style=C4, box=box.ROUNDED))

    elif action == "countdown":
        if args:
            do_countdown(args)
        else:
            console.print(Panel("用法: countdown [秒数]  如 countdown 10",
                                border_style=C4, box=box.ROUNDED))

    elif action == "todo":
        handle_todo(args)

    elif action == "echo":
        if args:
            do_echo(args)
        else:
            console.print(Panel("用法: echo [文字]，如 echo 你好世界",
                                border_style=C4, box=box.ROUNDED))

    elif action == "rainbow":
        if args:
            do_rainbow(args)
        else:
            do_rainbow("Miaoyuan CLI 青蓝世界！")

    elif action == "weather":
        show_weather()

    elif action == "color":
        if args:
            show_color(args)
        else:
            show_color("")

    elif action == "matrix":
        do_matrix()

    elif action == "whoami":
        show_whoami()

    elif action == "history":
        show_history()

    elif action == "about":
        show_about()

    elif action == "clear":
        console.clear()
        show_banner()

    else:
        text = Text()
        text.append(f"未知命令: ", style="bright_red")
        text.append(f"'{cmd}'", style="bold")
        text.append("\n输入 ", style=DIM)
        text.append("help", style=f"bold {ACCENT}")
        text.append(" 查看可用命令", style=DIM)
        console.print(Panel(text, border_style="red", box=box.ROUNDED))

    return True


def main():
    """主循环"""
    try:
        show_banner()

        while True:
            console.print()
            prompt_parts = [
                (Text("苗远", style=f"bold {C2}")),
                (Text(" @ ", style=DIM)),
                (Text("cli", style=C3)),
                (Text(" > ", style=C4)),
            ]
            prompt = Text.assemble(*prompt_parts)

            try:
                cmd = Prompt.ask(prompt)
            except KeyboardInterrupt:
                console.print()
                console.print(Panel(Align.center(cyan_text("再见！")),
                                    border_style=C4, box=box.DOUBLE))
                break
            except EOFError:
                break

            if not process_command(cmd):
                break

    except KeyboardInterrupt:
        console.print()
        console.print(Panel(Align.center(cyan_text("再见！")),
                            border_style=C4, box=box.DOUBLE))
    except Exception as e:
        console.print(f"\n[red]发生错误: {e}[/red]")


if __name__ == "__main__":
    main()
