#!/usr/bin/env python3
"""
إعدادات وأعدادات الأداة Silver-hand
Silver-hand Configuration Settings

Developer: SayerLinux
Email: SayerLinux1@gmail.com
"""

import os
from pathlib import Path


class Settings:
    """
    فئة الإعدادات الرئيسية للأداة
    """
    
    # معلومات الأداة
    TOOL_NAME = "Silver-hand"
    VERSION = "1.0.0"
    DEVELOPER = "SayerLinux"
    EMAIL = "SayerLinux1@gmail.com"
    LICENSE = "Educational & Ethical Use Only"
    
    # المسارات
    BASE_DIR = Path(__file__).parent.parent
    MODULES_DIR = BASE_DIR / "modules"
    REPORTS_DIR = BASE_DIR / "reports"
    CONFIG_DIR = BASE_DIR / "config"
    UTILS_DIR = BASE_DIR / "utils"
    WORDLISTS_DIR = BASE_DIR / "wordlists"
    POC_ENGINE_DIR = BASE_DIR / "poc_engine"
    
    # إعدادات الشبكة
    DEFAULT_TIMEOUT = 10
    DEFAULT_THREADS = 50
    MAX_THREADS = 200
    DEFAULT_PORT_RANGE = "1-65535"
    COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 465, 587, 993, 995, 3306, 3389, 5432, 5900, 6379, 8080, 8443, 9200, 27017]
    
    # إعدادات الـ HTTP/Web
    DEFAULT_USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    HTTP_TIMEOUT = 30
    HTTP_RETRIES = 3
    MAX_REDIRECTS = 5
    
    # إعدادات السلامة والأمان
    SAFE_MODE = True
    RATE_LIMIT = 1.0  # ثانية بين الطلبات
    MAX_REQUESTS_PER_MINUTE = 60
    RESPECT_ROBOTS_TXT = True
    
    # إعدادات التقارير
    DEFAULT_REPORT_FORMAT = "html"
    SUPPORTED_REPORT_FORMATS = ["pdf", "html", "json", "xml", "md"]
    INCLUDE_SCREENSHOTS = False
    INCLUDE_EVIDENCE = True
    
    # إعدادات التسجيل (Logging)
    LOG_LEVEL = "INFO"
    LOG_FILE = BASE_DIR / "logs" / "silver_hand.log"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # المفاتيح والـ API Keys (يتم تحميلها من متغيرات البيئة)
    SHODAN_API_KEY = os.getenv("SHODAN_API_KEY", "")
    CENSYS_API_ID = os.getenv("CENSYS_API_ID", "")
    CENSYS_API_SECRET = os.getenv("CENSYS_API_SECRET", "")
    VULNERS_API_KEY = os.getenv("VULNERS_API_KEY", "")
    
    # قائمة أنواع الـ Payloads المدعومة
    PAYLOAD_TYPES = {
        "sqli": ["error_based", "union_based", "boolean_blind", "time_blind"],
        "xss": ["reflected", "stored", "dom", "blind"],
        "command_injection": ["direct", "blind", "time_based"],
        "path_traversal": ["absolute", "relative", "null_byte"],
        "xxe": ["inline", "out_of_band"],
        "ssrf": ["direct", "blind", "time_based"]
    }


# إنشاء نسخة عامة من الإعدادات
settings = Settings()
