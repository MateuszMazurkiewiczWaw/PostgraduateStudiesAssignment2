#!/usr/bin/env python3
"""
Base FileWriter class
"""

from pathlib import Path


class FileWriter:
    def __init__(self, path: str):
        self.path = Path(path)

    def __enter__(self):
        self.file = open(self.path, 'w', encoding='utf-8')
        return self.file  # Zwracamy file handle

    def __exit__(self, exc_type, exc_value, exc_tb):
        if self.file:
            self.file.close()
        return False  # Nie tlumimy wyjątkow