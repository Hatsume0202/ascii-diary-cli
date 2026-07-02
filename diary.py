#!/usr/bin/env python3
"""
ASCII Diary CLI - 终端ASCII日记工具

一个使用纯Python标准库实现的终端ASCII日记工具。
支持写日记、查看历史、搜索和删除等功能，
根据心情生成对应的ASCII表情艺术字。
"""

from ui import DiaryUI


def main():
    """程序入口"""
    try:
        app = DiaryUI()
        app.run()
    except KeyboardInterrupt:
        from ascii_art import Colors, color_text
        print()
        print(color_text("\n  🌟 感谢使用 ASCII Diary！再见！ 🌟", Colors.BRIGHT_CYAN + Colors.BOLD))
        print()
    except Exception as e:
        from ascii_art import Colors, color_text
        print(color_text(f"\n  ❌ 程序出现错误: {e}", Colors.RED))
        print(color_text("  💡 请检查后重试或报告问题", Colors.YELLOW))
        return 1
    return 0


if __name__ == "__main__":
    exit(main())
