"""工具函数模块 - 纯Python标准库实现"""

import os
import sys
from datetime import datetime


def clear_screen():
    """清屏函数"""
    if os.name == "nt":  # Windows
        os.system("cls")
    else:  # Unix/Linux/MacOS
        os.system("clear")


def get_today_date():
    """获取今天的日期字符串"""
    return datetime.now().strftime("%Y-%m-%d")


def validate_date(date_str):
    """验证日期格式是否正确"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_mood(mood, valid_moods):
    """验证心情标签是否有效"""
    return mood.lower() in valid_moods


def read_multiline_input(prompt="请输入内容（输入空行结束）："):
    """读取多行输入，空行结束"""
    print(prompt)
    print("（输入两个空行或输入 /q 结束输入）")
    lines = []
    empty_count = 0
    while True:
        try:
            line = input()
        except (EOFError, KeyboardInterrupt):
            break
        if line.strip() == "/q":
            break
        if line.strip() == "":
            empty_count += 1
            if empty_count >= 2:
                break
            lines.append(line)
        else:
            empty_count = 0
            lines.append(line)
    # 去除末尾的空行
    while lines and lines[-1].strip() == "":
        lines.pop()
    return "\n".join(lines)


def read_single_line(prompt, default=None):
    """读取单行输入"""
    try:
        if default:
            value = input(f"{prompt} [{default}]: ").strip()
            return value if value else default
        else:
            return input(f"{prompt}: ").strip()
    except (EOFError, KeyboardInterrupt):
        return default or ""


def confirm(prompt="确认？(y/n): "):
    """确认提示"""
    try:
        result = input(prompt).strip().lower()
        return result in ("y", "yes", "是", "确认", "")
    except (EOFError, KeyboardInterrupt):
        return False


def pause():
    """暂停等待用户按回车"""
    try:
        input("\n按回车键继续...")
    except (EOFError, KeyboardInterrupt):
        pass


def format_date_display(date_str):
    """格式化日期显示"""
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        weekdays = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
        wd = weekdays[dt.weekday()]
        return f"{date_str} ({wd})"
    except ValueError:
        return date_str
