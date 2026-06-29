#!/usr/bin/env python3
"""
ألوان الطرفية للأداة Silver-hand
Terminal Colors Module for Silver-hand

Developer: SayerLinux
Email: SayerLinux1@gmail.com
"""

import os
import sys


class Colors:
    """
    فئة الألوان للاستخدام في الطرفية
    """
    
    # الألوان الأساسية (ANSI Escape Codes)
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"
    HIDDEN = "\033[8m"
    STRIKETHROUGH = "\033[9m"
    
    # الألوان العادية (Foreground)
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # الألوان الساطعة (Bright Foreground)
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # خلفيات (Background)
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"
    
    # أنماط مخصصة للأداة
    PRIMARY = BLUE
    SUCCESS = GREEN
    WARNING = YELLOW
    ERROR = RED
    INFO = CYAN
    HIGHLIGHT = BRIGHT_YELLOW
    
    @staticmethod
    def print_status(message: str, status: str = "info"):
        """
        طباعة رسالة حالة ملونة
        
        Args:
            message: الرسالة
            status: نوع الحالة (info, success, warning, error)
        """
        prefixes = {
            "info": ("[i]", Colors.INFO),
            "success": ("[+]", Colors.SUCCESS),
            "warning": ("[!]", Colors.WARNING),
            "error": ("[x]", Colors.ERROR)
        }
        
        prefix, color = prefixes.get(status, ("[?]", Colors.INFO))
        print(f"{color}{prefix} {message}{Colors.RESET}")


# إنشاء نسخة عامة من الألوان
colors = Colors()
