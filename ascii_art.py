"""ASCII表情和艺术字模块 - 纯Python标准库实现"""


class Colors:
    """ANSI终端颜色常量"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"

    # 前景色
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # 亮色
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # 背景色
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"


# 心情对应的颜色
MOOD_COLORS = {
    "happy": Colors.YELLOW,
    "sad": Colors.BLUE,
    "calm": Colors.GREEN,
    "excited": Colors.MAGENTA,
    "sleepy": Colors.CYAN,
    "angry": Colors.RED,
    "anxious": Colors.BRIGHT_YELLOW,
    "grateful": Colors.BRIGHT_GREEN,
    "default": Colors.WHITE,
}

# 心情对应的ASCII表情
MOOD_FACES = {
    "happy": [
        "  ╭─────────────────────────╮",
        "  │    ₍ᐢ•ᴗ•ᐢ₎ ♪             │",
        "  │    ✧ 开心到飞起 ✧        │",
        "  │    \\(^_^)/               │",
        "  ╰─────────────────────────╯",
    ],
    "sad": [
        "  ╭─────────────────────────╮",
        "  │    (T_T)                │",
        "  │    ˃̣̣̥᷄⌓˂̣̣̥᷅             │",
        "  │    心情有点低落...       │",
        "  ╰─────────────────────────╯",
    ],
    "calm": [
        "  ╭─────────────────────────╮",
        "  │    (__).oO              │",
        "  │    ～ 静心 ～            │",
        "  │    岁月静好             │",
        "  ╰─────────────────────────╯",
    ],
    "excited": [
        "  ╭─────────────────────────╮",
        "  │  ☆*:.｡.o(≧▽≦)o.｡.:*☆  │",
        "  │    ˚✧₊⁺ 超兴奋 ⁺₊✧˚    │",
        "  │    今天太棒啦！！        │",
        "  ╰─────────────────────────╯",
    ],
    "sleepy": [
        "  ╭─────────────────────────╮",
        "  │    (－_－)zzZ            │",
        "  │    ˘˘˘ 好困 ˘˘˘        │",
        "  │    想睡觉了...           │",
        "  ╰─────────────────────────╯",
    ],
    "angry": [
        "  ╭─────────────────────────╮",
        "  │    (╬ Ò﹏Ó)             │",
        "  │    ！！！愤怒！！！       │",
        "  │    今天很生气！！         │",
        "  ╰─────────────────────────╯",
    ],
    "anxious": [
        "  ╭─────────────────────────╮",
        "  │    (´･_･`)              │",
        "  │    ˚‧º·(˚ ˃̣̣̥᷄⌓˂̣̣̥᷅ )‧º·˚ │",
        "  │    有点焦虑呢...         │",
        "  ╰─────────────────────────╯",
    ],
    "grateful": [
        "  ╭─────────────────────────╮",
        "  │    (人•͈ᴗ•͈)            │",
        "  │    ♡ 感恩的心 ♡         │",
        "  │    感谢今天的一切        │",
        "  ╰─────────────────────────╯",
    ],
}

# 心情的中文名称
MOOD_NAMES = {
    "happy": "开心",
    "sad": "难过",
    "calm": "平静",
    "excited": "兴奋",
    "sleepy": "困倦",
    "angry": "生气",
    "anxious": "焦虑",
    "grateful": "感恩",
}


def get_ascii_face(mood):
    """获取心情对应的ASCII表情"""
    return MOOD_FACES.get(mood, MOOD_FACES["happy"])


def get_mood_color(mood):
    """获取心情对应的颜色"""
    return MOOD_COLORS.get(mood, MOOD_COLORS["default"])


def get_mood_name(mood):
    """获取心情的中文名称"""
    return MOOD_NAMES.get(mood, mood)


def get_mood_icon(mood):
    """获取心情对应的图标表情"""
    icons = {
        "happy": "(＾▽＾)",
        "sad": "(T_T)",
        "calm": "(−‿−)",
        "excited": "(≧▽≦)",
        "sleepy": "(−_−)zzZ",
        "angry": "(╬ Ò﹏Ó)",
        "anxious": "(´･_･`)",
        "grateful": "(人•͈ᴗ•͈)",
    }
    return icons.get(mood, "(^_^)")


def get_title_art():
    """获取ASCII艺术字标题"""
    title = """
    █████╗ ███████╗ ██████╗██╗██╗
   ██╔══██╗██╔════╝██╔════╝██║██║
   ███████║███████╗██║     ██║██║
   ██╔══██║╚════██║██║     ██║██║
   ██║  ██║███████║╚██████╗██║██║
   ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝╚═╝
    ██████╗ ██╗ █████╗ ██████╗ ██╗   ██╗
    ██╔══██╗██║██╔══██╗██╔══██╗╚██╗ ██╔╝
    ██║  ██║██║███████║██████╔╝ ╚████╔╝
    ██║  ██║██║██╔══██║██╔══██╗  ╚██╔╝
    ██████╔╝██║██║  ██║██║  ██║   ██║
    ╚═════╝ ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝
    """
    return title


def get_border(width=50, char="═"):
    """获取装饰边框线"""
    return char * width


def get_small_border(width=40, char="─"):
    """获取小型装饰边框线"""
    return char * width


def color_text(text, color):
    """给文本添加颜色"""
    return f"{color}{text}{Colors.RESET}"
