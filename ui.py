"""终端UI交互模块 - 纯Python标准库实现"""

from ascii_art import (
    Colors, get_title_art, get_border, get_small_border,
    get_ascii_face, get_mood_color, get_mood_name,
    get_mood_icon, color_text, MOOD_FACES, MOOD_NAMES,
)
from utils import clear_screen, read_single_line, read_multiline_input, confirm, pause, format_date_display, get_today_date
from storage import DiaryStorage
from models import DiaryEntry


class DiaryUI:
    """日记终端UI交互类"""

    def __init__(self):
        self.storage = DiaryStorage()

    def print_colored_banner(self):
        """打印彩色标题横幅"""
        clear_screen()
        title = get_title_art()
        print(color_text(Colors.CYAN, Colors.BOLD + ""))
        for line in title.split("\n"):
            # 交替颜色
            print(color_text(line, Colors.BRIGHT_CYAN + Colors.BOLD))
        print()

    def print_mood_menu(self):
        """打印心情选择菜单"""
        print(color_text("\n  📋 选择你的心情：", Colors.BRIGHT_WHITE + Colors.BOLD))
        print(get_small_border(46))
        moods = list(MOOD_NAMES.keys())
        for i, mood in enumerate(moods, 1):
            name = MOOD_NAMES[mood]
            icon = get_mood_icon(mood)
            color = get_mood_color(mood)
            line = f"  {i}. {icon}  {name} ({mood})"
            print(color_text(line, color))
        print(get_small_border(46))
        return moods

    def main_menu(self):
        """显示主菜单"""
        self.print_colored_banner()

        count = self.storage.count()
        print(color_text(f"  📊 共有 {count} 篇日记", Colors.BRIGHT_WHITE))
        print()

        print(color_text("  ╔══════════════════════════════╗", Colors.CYAN))
        print(color_text("  ║        🌟 主  菜  单 🌟       ║", Colors.CYAN))
        print(color_text("  ╠══════════════════════════════╣", Colors.CYAN))
        print(color_text("  ║                              ║", Colors.CYAN))
        print(color_text("  ║  " + Colors.GREEN + "  📝  1. 写日记" + Colors.CYAN + "            ║", Colors.CYAN))
        print(color_text("  ║  " + Colors.YELLOW + "  📖  2. 查看历史日记" + Colors.CYAN + "      ║", Colors.CYAN))
        print(color_text("  ║  " + Colors.BLUE + "  🔍  3. 搜索日记" + Colors.CYAN + "          ║", Colors.CYAN))
        print(color_text("  ║  " + Colors.MAGENTA + "  🗑️  4. 删除日记" + Colors.CYAN + "          ║", Colors.CYAN))
        print(color_text("  ║  " + Colors.RED + "  🚪  5. 退出" + Colors.CYAN + "              ║", Colors.CYAN))
        print(color_text("  ║                              ║", Colors.CYAN))
        print(color_text("  ╚══════════════════════════════╝", Colors.CYAN))
        print()

        try:
            choice = input(color_text("  💫 请选择操作 [1-5]: ", Colors.BRIGHT_WHITE)).strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            return "5"

    def write_diary(self):
        """写日记"""
        self.print_colored_banner()

        print(color_text("  📝  === 写 日 记 ===", Colors.GREEN + Colors.BOLD))
        print(get_border(46))
        print()

        # 输入日期
        today = get_today_date()
        date_str = read_single_line("  日期", today)
        while date_str and date_str != today:
            from utils import validate_date
            if validate_date(date_str):
                break
            print(color_text("  ❌ 日期格式错误！请使用 YYYY-MM-DD 格式", Colors.RED))
            date_str = read_single_line("  日期", today)
        if not date_str:
            date_str = today

        # 选择心情
        moods = self.print_mood_menu()
        print()
        mood_choice = read_single_line("  请选择心情编号或输入心情名称", "1")
        if mood_choice.isdigit():
            idx = int(mood_choice) - 1
            if 0 <= idx < len(moods):
                mood = moods[idx]
            else:
                print(color_text("  ❌ 无效选择，默认设为 happy", Colors.RED))
                mood = "happy"
        else:
            mood = mood_choice.lower()
            if mood not in MOOD_NAMES:
                print(color_text(f"  ❌ 无效心情 '{mood}'，默认设为 happy", Colors.RED))
                mood = "happy"

        mood_name = MOOD_NAMES[mood]
        mood_color = get_mood_color(mood)
        print(color_text(f"\n  💖 心情: {mood_name} ({mood})", mood_color))

        # 显示ASCII表情预览
        print(color_text(f"\n  📌 你的心情表情：", Colors.BRIGHT_WHITE))
        face = get_ascii_face(mood)
        for line in face:
            print(color_text(line, mood_color))

        print()

        # 输入标题
        title = read_single_line("  标题")
        while not title:
            print(color_text("  ❌ 标题不能为空！", Colors.RED))
            title = read_single_line("  标题")
            if title:
                break

        # 输入内容
        content = read_multiline_input("\n  📝 正文（输入两个空行或 /q 结束）")

        # 确认保存
        print()
        print(get_border(46))
        print(color_text("  📋 日记预览：", Colors.CYAN + Colors.BOLD))
        print(color_text(f"  日期：{format_date_display(date_str)}", Colors.WHITE))
        print(color_text(f"  心情：{mood_name} {get_mood_icon(mood)}", mood_color))
        print(color_text(f"  标题：{title}", Colors.WHITE))
        print(color_text(f"  正文：{content[:50]}{'...' if len(content) > 50 else ''}", Colors.WHITE))
        print(get_border(46))

        if confirm(color_text("\n  💾 确认保存这篇日记吗？(Y/n): ", Colors.BRIGHT_GREEN)):
            entry = DiaryEntry(
                date=date_str,
                mood=mood,
                title=title,
                content=content,
                ascii_face="\n".join(MOOD_FACES[mood]),
            )
            self.storage.save(entry)
            print(color_text("\n  ✅ 日记保存成功！ ✨", Colors.BRIGHT_GREEN + Colors.BOLD))
        else:
            print(color_text("\n  ⏭️  已取消保存", Colors.YELLOW))

        pause()

    def view_history(self):
        """查看历史日记列表"""
        self.print_colored_banner()

        print(color_text("  📖  === 历 史 日 记 ===", Colors.YELLOW + Colors.BOLD))
        print(get_border(46))

        entries = self.storage.get_all()
        if not entries:
            print(color_text("\n  📭 还没有写过日记哦，快去写一篇吧！", Colors.BRIGHT_YELLOW))
            pause()
            return

        print(color_text(f"\n  📊 共找到 {len(entries)} 篇日记", Colors.BRIGHT_WHITE))
        print()

        for i, entry in enumerate(entries, 1):
            mood_color = get_mood_color(entry.mood)
            mood_icon = get_mood_icon(entry.mood)
            mood_name = get_mood_name(entry.mood)
            date_display = format_date_display(entry.date)

            print(color_text(f"  ════════════════════════════════", mood_color))
            print(color_text(f"  📌 第 {i} 篇", mood_color))
            print(color_text(f"  📅 {date_display}", Colors.WHITE))
            print(color_text(f"  💖 {mood_icon} {mood_name}", mood_color))
            print(color_text(f"  📎 {entry.preview(35)}", Colors.BRIGHT_WHITE))
            print(color_text(f"  ⏰ {entry.created_at}", Colors.DIM))

        print(color_text(f"\n  ════════════════════════════════", Colors.CYAN))
        print()

        # 选择查看详情
        choice = read_single_line("  输入编号查看详情（直接回车返回）", "")
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(entries):
                self.view_diary_detail(entries, idx)
                return
            else:
                print(color_text("  ❌ 无效编号！", Colors.RED))
                pause()
        elif choice:
            # 可能输入的是日期
            from utils import validate_date
            if validate_date(choice):
                filtered = self.storage.search_by_date(choice)
                if filtered:
                    self.show_filtered_diaries(filtered, f"日期 {choice}")
                else:
                    print(color_text(f"  📭 没有找到 {choice} 的日记", Colors.YELLOW))
                    pause()
            else:
                print(color_text("  ❌ 无效输入！", Colors.RED))
                pause()

    def view_diary_detail(self, entries, index):
        """查看单篇日记详情"""
        entry = entries[index]
        mood_color = get_mood_color(entry.mood)
        mood_name = get_mood_name(entry.mood)
        mood_icon = get_mood_icon(entry.mood)
        date_display = format_date_display(entry.date)

        self.print_colored_banner()

        print(color_text("  📖  === 日 记 详 情 ===", Colors.CYAN + Colors.BOLD))
        print(get_border(46))
        print()

        # ASCII表情展示
        face_lines = entry.ascii_face.split("\n") if entry.ascii_face else get_ascii_face(entry.mood)
        for line in face_lines:
            print(color_text(line, mood_color))

        print()
        print(color_text(f"  📅 日期：{date_display}", Colors.BRIGHT_WHITE))
        print(color_text(f"  💖 心情：{mood_icon} {mood_name}", mood_color))
        print(color_text(f"  ⏰ 创建时间：{entry.created_at}", Colors.DIM))
        print()
        print(color_text(f"  📌 标题：", Colors.BRIGHT_WHITE + Colors.BOLD))
        print(color_text(f"  {entry.title}", Colors.WHITE + Colors.BOLD))
        print()
        print(color_text(f"  📝 正文：", Colors.BRIGHT_WHITE + Colors.BOLD))
        print(color_text(f"  {entry.content}", Colors.WHITE))

        print()
        print(get_border(46))
        pause()

    def show_filtered_diaries(self, entries, filter_desc):
        """显示筛选后的日记列表"""
        self.print_colored_banner()

        print(color_text(f"  🔍  === 搜索结果：{filter_desc} ===", Colors.BLUE + Colors.BOLD))
        print(get_border(46))

        if not entries:
            print(color_text(f"\n  📭 没有找到匹配的日记", Colors.YELLOW))
            pause()
            return

        print(color_text(f"\n  📊 共找到 {len(entries)} 篇日记", Colors.BRIGHT_WHITE))
        print()

        for i, entry in enumerate(entries, 1):
            mood_color = get_mood_color(entry.mood)
            mood_icon = get_mood_icon(entry.mood)
            print(color_text(f"  {i}. [{entry.date}] {mood_icon} {entry.preview(40)}", mood_color))

        print()
        choice = read_single_line("  输入编号查看详情（直接回车返回）", "")
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(entries):
                self.view_diary_detail(entries, idx)

    def search_diary(self):
        """搜索日记"""
        self.print_colored_banner()

        print(color_text("  🔍  === 搜 索 日 记 ===", Colors.BLUE + Colors.BOLD))
        print(get_border(46))
        print()
        print(color_text("  请选择搜索方式：", Colors.BRIGHT_WHITE))
        print(color_text("  1. 按日期搜索", Colors.CYAN))
        print(color_text("  2. 按心情搜索", Colors.MAGENTA))
        print(color_text("  3. 按关键词搜索", Colors.GREEN))
        print(color_text("  4. 返回主菜单", Colors.YELLOW))
        print(get_small_border(30))

        choice = read_single_line("\n  请选择", "4")

        if choice == "1":
            date_str = read_single_line("  输入日期 (YYYY-MM-DD)", "")
            if date_str:
                from utils import validate_date
                if validate_date(date_str):
                    results = self.storage.search_by_date(date_str)
                    self.show_filtered_diaries(results, f"日期 {date_str}")
                else:
                    print(color_text("  ❌ 日期格式错误！", Colors.RED))
                    pause()

        elif choice == "2":
            print(color_text("\n  可选心情：", Colors.BRIGHT_WHITE))
            for mood, name in MOOD_NAMES.items():
                icon = get_mood_icon(mood)
                color = get_mood_color(mood)
                print(color_text(f"    {mood} - {icon} {name}", color))

            mood = read_single_line("\n  输入心情名称", "").lower()
            if mood in MOOD_NAMES:
                results = self.storage.search_by_mood(mood)
                self.show_filtered_diaries(results, f"心情 {MOOD_NAMES[mood]}")
            else:
                print(color_text("  ❌ 无效的心情名称！", Colors.RED))
                pause()

        elif choice == "3":
            keyword = read_single_line("  输入关键词", "")
            if keyword:
                results = self.storage.search_by_keyword(keyword)
                self.show_filtered_diaries(results, f"关键词 '{keyword}'")
            else:
                print(color_text("  ❌ 关键词不能为空！", Colors.RED))
                pause()

    def delete_diary(self):
        """删除日记"""
        self.print_colored_banner()

        print(color_text("  🗑️   === 删 除 日 记 ===", Colors.RED + Colors.BOLD))
        print(get_border(46))

        entries = self.storage.get_all()
        if not entries:
            print(color_text("\n  📭 还没有写过日记呢！", Colors.YELLOW))
            pause()
            return

        print(color_text(f"\n  📊 共有 {len(entries)} 篇日记", Colors.BRIGHT_WHITE))
        print()

        for i, entry in enumerate(entries, 1):
            mood_icon = get_mood_icon(entry.mood)
            print(color_text(f"  {i}. [{entry.date}] {mood_icon} {entry.preview(40)}", Colors.WHITE))

        print()
        choice = read_single_line("  输入要删除的编号（直接回车取消）", "")
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(entries):
                entry = entries[idx]
                print(color_text(f"\n  ⚠️  确认删除：", Colors.RED + Colors.BOLD))
                print(color_text(f"  [{entry.date}] {entry.title}", Colors.WHITE))
                if confirm(color_text("  确定删除？(y/N): ", Colors.RED)):
                    # 需要从原始存储中删除（未反转的）
                    all_entries = self.storage._load_all()
                    real_idx = len(all_entries) - 1 - idx
                    deleted = self.storage.delete(real_idx)
                    if deleted:
                        print(color_text("  ✅ 日记已删除", Colors.GREEN))
                    else:
                        print(color_text("  ❌ 删除失败", Colors.RED))
                else:
                    print(color_text("  ⏭️  已取消删除", Colors.YELLOW))
            else:
                print(color_text("  ❌ 无效编号！", Colors.RED))
        else:
            print(color_text("  ⏭️  已取消操作", Colors.YELLOW))

        pause()

    def run(self):
        """运行主循环"""
        while True:
            choice = self.main_menu()
            if choice == "1":
                self.write_diary()
            elif choice == "2":
                self.view_history()
            elif choice == "3":
                self.search_diary()
            elif choice == "4":
                self.delete_diary()
            elif choice == "5":
                self.print_colored_banner()
                print(color_text("\n  🌟 感谢使用 ASCII Diary！", Colors.BRIGHT_CYAN + Colors.BOLD))
                print(color_text("  💫 愿你每一天都充满美好 💫\n", Colors.BRIGHT_MAGENTA + Colors.ITALIC))
                break
            else:
                print(color_text("  ❌ 无效选择，请重新输入！", Colors.RED))
                pause()
