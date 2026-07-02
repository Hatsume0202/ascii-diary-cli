"""日记数据模型 - 使用纯Python标准库"""

import json
from datetime import datetime


class DiaryEntry:
    """日记条目类"""

    def __init__(self, date, mood, title, content, ascii_face, created_at=None):
        self.date = date  # 日期字符串 YYYY-MM-DD
        self.mood = mood  # 心情标签
        self.title = title  # 标题
        self.content = content  # 正文内容
        self.ascii_face = ascii_face  # ASCII表情
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        """序列化为字典"""
        return {
            "date": self.date,
            "mood": self.mood,
            "title": self.title,
            "content": self.content,
            "ascii_face": self.ascii_face,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        """从字典反序列化"""
        return cls(
            date=data["date"],
            mood=data["mood"],
            title=data["title"],
            content=data["content"],
            ascii_face=data.get("ascii_face", ""),
            created_at=data.get("created_at", ""),
        )

    def preview(self, max_length=30):
        """生成标题预览"""
        if len(self.title) > max_length:
            return self.title[:max_length] + "..."
        return self.title

    def __str__(self):
        return f"[{self.date}] {self.mood} - {self.title}"
