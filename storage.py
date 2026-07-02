"""文件存储模块 - 使用json标准库实现"""

import json
import os
from datetime import datetime
from models import DiaryEntry

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
DATA_FILE = os.path.join(DATA_DIR, "diary.json")


class DiaryStorage:
    """日记存储管理类"""

    def __init__(self, data_dir=None):
        self.data_dir = data_dir or DATA_DIR
        self.data_file = os.path.join(self.data_dir, "diary.json")
        self._ensure_data_dir()

    def _ensure_data_dir(self):
        """确保数据目录存在"""
        os.makedirs(self.data_dir, exist_ok=True)
        if not os.path.exists(self.data_file):
            self._save_all([])

    def _load_all(self):
        """加载所有日记条目"""
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [DiaryEntry.from_dict(item) for item in data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_all(self, entries):
        """保存所有日记条目"""
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([entry.to_dict() for entry in entries], f, ensure_ascii=False, indent=2)

    def save(self, entry):
        """保存一篇日记"""
        entries = self._load_all()
        entries.append(entry)
        self._save_all(entries)
        return True

    def get_all(self):
        """获取所有日记（按时间倒序）"""
        entries = self._load_all()
        entries.reverse()
        return entries

    def get_by_index(self, index):
        """根据索引获取日记"""
        entries = self._load_all()
        if 0 <= index < len(entries):
            return entries[index]
        return None

    def search_by_date(self, date_str):
        """按日期筛选日记"""
        entries = self._load_all()
        results = [e for e in entries if e.date == date_str]
        results.reverse()
        return results

    def search_by_mood(self, mood):
        """按心情筛选日记"""
        entries = self._load_all()
        results = [e for e in entries if e.mood == mood]
        results.reverse()
        return results

    def search_by_keyword(self, keyword):
        """按关键词搜索日记（标题和内容）"""
        entries = self._load_all()
        keyword = keyword.lower()
        results = [
            e
            for e in entries
            if keyword in e.title.lower() or keyword in e.content.lower()
        ]
        results.reverse()
        return results

    def delete(self, index):
        """根据索引删除日记"""
        entries = self._load_all()
        if 0 <= index < len(entries):
            deleted = entries.pop(index)
            self._save_all(entries)
            return deleted
        return None

    def count(self):
        """获取日记总数"""
        return len(self._load_all())

    def get_dates_range(self):
        """获取所有日记的日期范围"""
        entries = self._load_all()
        if not entries:
            return None, None
        dates = [e.date for e in entries]
        return min(dates), max(dates)
