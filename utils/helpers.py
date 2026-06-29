#!/usr/bin/env python3
"""
دوال مساعدة للأداة Silver-hand
Helper Utilities for Silver-hand

Developer: SayerLinux
Email: SayerLinux1@gmail.com
"""

import re
import socket
import ipaddress
import hashlib
import base64
import urllib.parse
import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Union, Any
from urllib.parse import urlparse, parse_qs


class Helpers:
    """
    فئة الدوال المساعدة
    """
    
    @staticmethod
    def is_valid_ip(target: str) -> bool:
        """
        التحقق مما إذا كان النص عنوان IP صالح
        
        Args:
            target: النص المراد التحقق منه
            
        Returns:
            True إذا كان IP صالح، False خلاف ذلك
        """
        try:
            ipaddress.ip_address(target)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def is_valid_domain(domain: str) -> bool:
        """
        التحقق مما إذا كان النص اسم نطاق صالح
        
        Args:
            domain: النص المراد التحقق منه
            
        Returns:
            True إذا كان نطاق صالح، False خلاف ذلك
        """
        pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$'
        return bool(re.match(pattern, domain)) and len(domain) <= 253
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """
        التحقق مما إذا كان النص URL صالح
        
        Args:
            url: النص المراد التحقق منه
            
        Returns:
            True إذا كان URL صالح، False خلاف ذلك
        """
        try:
            result = urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except:
            return False
    
    @staticmethod
    def normalize_target(target: str) -> Dict[str, Any]:
        """
        توحيد وتصنيف الهدف (IP, Domain, URL)
        
        Args:
            target: الهدف المراد تحليله
            
        Returns:
            قاموس يحتوي على معلومات الهدف
        """
        result = {
            'original': target,
            'type': None,
            'ip': None,
            'domain': None,
            'url': None,
            'port': None,
            'path': None,
            'query': None
        }
        
        # التحقق مما إذا كان URL
        if Helpers.is_valid_url(target):
            parsed = urlparse(target)
            result['type'] = 'url'
            result['url'] = target
            result['scheme'] = parsed.scheme
            result['port'] = parsed.port if parsed.port else (443 if parsed.scheme == 'https' else 80)
            result['path'] = parsed.path
            result['query'] = parsed.query
            
            # استخراج النطاق من netloc
            netloc = parsed.netloc
            if ':' in netloc:
                netloc = netloc.split(':')[0]
            
            if Helpers.is_valid_ip(netloc):
                result['ip'] = netloc
            else:
                result['domain'] = netloc
                
        # التحقق مما إذا كان IP
        elif Helpers.is_valid_ip(target):
            result['type'] = 'ip'
            result['ip'] = target
            
        # التحقق مما إذا كان Domain
        elif Helpers.is_valid_domain(target):
            result['type'] = 'domain'
            result['domain'] = target
            
        else:
            result['type'] = 'unknown'
            
        return result
    
    @staticmethod
    def get_target_type(target: str) -> str:
        """
        الحصول على نوع الهدف
        
        Args:
            target: الهدف المراد تحليله
            
        Returns:
            نوع الهدف (ip, domain, url, unknown)
        """
        if Helpers.is_valid_url(target):
            return "url"
        elif Helpers.is_valid_ip(target):
            return "ip"
        elif Helpers.is_valid_domain(target):
            return "domain"
        else:
            return "unknown"
    
    @staticmethod
    def encode_base64(data: Union[str, bytes]) -> str:
        """
        تشفير البيانات باستخدام Base64
        
        Args:
            data: البيانات المراد تشفيرها
            
        Returns:
            النص المشفر
        """
        if isinstance(data, str):
            data = data.encode('utf-8')
        return base64.b64encode(data).decode('utf-8')
    
    @staticmethod
    def decode_base64(data: str) -> str:
        """
        فك تشفير Base64
        
        Args:
            data: النص المشفر
            
        Returns:
            النص الأصلي
        """
        return base64.b64decode(data).decode('utf-8')
    
    @staticmethod
    def calculate_md5(data: Union[str, bytes]) -> str:
        """
        حساب MD5 hash
        
        Args:
            data: البيانات المراد حساب hash لها
            
        Returns:
            MD5 hash
        """
        if isinstance(data, str):
            data = data.encode('utf-8')
        return hashlib.md5(data).hexdigest()
    
    @staticmethod
    def calculate_sha256(data: Union[str, bytes]) -> str:
        """
        حساب SHA256 hash
        
        Args:
            data: البيانات المراد حساب hash لها
            
        Returns:
            SHA256 hash
        """
        if isinstance(data, str):
            data = data.encode('utf-8')
        return hashlib.sha256(data).hexdigest()
    
    @staticmethod
    def url_encode(data: str) -> str:
        """
        تشفير URL
        
        Args:
            data: النص المراد تشفيره
            
        Returns:
            النص المشفر
        """
        return urllib.parse.quote(data)
    
    @staticmethod
    def url_decode(data: str) -> str:
        """
        فك تشفير URL
        
        Args:
            data: النص المشفر
            
        Returns:
            النص الأصلي
        """
        return urllib.parse.unquote(data)
    
    @staticmethod
    def parse_query_string(query: str) -> Dict[str, List[str]]:
        """
        تحليل سلسلة الاستعلام
        
        Args:
            query: سلسلة الاستعلام
            
        Returns:
            قاموس بالمعلمات وقيمها
        """
        return parse_qs(query)
    
    @staticmethod
    def build_query_string(params: Dict[str, Any]) -> str:
        """
        بناء سلسلة استعلام
        
        Args:
            params: قاموس بالمعلمات
            
        Returns:
            سلسلة الاستعلام
        """
        return urllib.parse.urlencode(params)
    
    @staticmethod
    def get_timestamp(format: str = "%Y-%m-%d %H:%M:%S") -> str:
        """
        الحصول على الطابع الزمني الحالي
        
        Args:
            format: تنسيق الوقت
            
        Returns:
            الطابع الزمني
        """
        return datetime.now().strftime(format)
    
    @staticmethod
    def format_duration(seconds: float) -> str:
        """
        تنسيق المدة الزمنية
        
        Args:
            seconds: عدد الثواني
            
        Returns:
            المدة المنسقة
        """
        if seconds < 60:
            return f"{seconds:.2f}s"
        elif seconds < 3600:
            minutes = int(seconds // 60)
            secs = int(seconds % 60)
            return f"{minutes}m {secs}s"
        else:
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            return f"{hours}h {minutes}m"
    
    @staticmethod
    def sanitize_filename(filename: str) -> str:
        """
        تنظيف اسم الملف من الأحرف غير الآمنة
        
        Args:
            filename: اسم الملف
            
        Returns:
            اسم الملف الآمن
        """
        # استبدال الأحرف غير الآمنة
        unsafe_chars = '<>:"/\\|?*'
        for char in unsafe_chars:
            filename = filename.replace(char, '_')
        
        # إزالة المسافات البيضاء من البداية والنهاية
        filename = filename.strip()
        
        # تقصير الاسم إذا كان طويلاً جداً
        if len(filename) > 200:
            filename = filename[:200]
        
        return filename
    
    @staticmethod
    def truncate_string(text: str, max_length: int = 100, suffix: str = "...") -> str:
        """
        تقصير النص إذا كان أطول من الحد المحدد
        
        Args:
            text: النص المراد تقصيره
            max_length: الحد الأقصى للطول
            suffix: اللاحقة المضافة عند التقصير
            
        Returns:
            النص المقصور
        """
        if len(text) <= max_length:
            return text
        
        return text[:max_length - len(suffix)] + suffix
    
    @staticmethod
    def pluralize(count: int, singular: str, plural: str = None) -> str:
        """
        جعل الكلمة في صيغة الجمع إذا لزم الأمر
        
        Args:
            count: العدد
            singular: الصيغة المفردة
            plural: الصيغة الجمع (اختياري)
            
        Returns:
            الكلمة بالصيغة المناسبة
        """
        if plural is None:
            plural = singular + "s"
        
        return singular if count == 1 else plural


def main():
    """
    اختبار وحدة الألوان
    """
    print("Testing Colors Module...\n")
    
    Colors.print_banner_small()
    print()
    
    # اختبار حالات الطباعة
    Colors.print_status("This is an info message", "info")
    Colors.print_status("This is a success message", "success")
    Colors.print_status("This is a warning message", "warning")
    Colors.print_status("This is an error message", "error")
    Colors.print_status("This is a debug message", "debug")
    Colors.print_status("This is a highlight message", "highlight")
    
    print()
    
    # اختبار التلوين
    print("Color Test:")
    test_text = "Silver-hand"
    for color_name in ["BLUE", "GREEN", "RED", "YELLOW", "CYAN", "MAGENTA"]:
        colored = Colors.colorize(test_text, color_name)
        print(f"  {color_name}: {colored}")
    
    print()
    
    # اختبار الدوال المساعدة
    print("Helper Functions Test:")
    print(f"  Is valid IP (192.168.1.1): {Helpers.is_valid_ip('192.168.1.1')}")
    print(f"  Is valid IP (example.com): {Helpers.is_valid_ip('example.com')}")
    print(f"  Is valid Domain (example.com): {Helpers.is_valid_domain('example.com')}")
    print(f"  Is valid URL (https://example.com): {Helpers.is_valid_url('https://example.com')}")
    
    target_info = Helpers.normalize_target("https://example.com:8080/path?query=value")
    print(f"\n  Normalized Target: {json.dumps(target_info, indent=2)}")
    
    print(f"\n  Timestamp: {Helpers.get_timestamp()}")
    print(f"  Formatted Duration (3665s): {Helpers.format_duration(3665)}")
    print(f"  Sanitized Filename: {Helpers.sanitize_filename('file<name>|with*illegal?chars.txt')}")
    print(f"  Truncated String: {Helpers.truncate_string('This is a very long string that needs to be truncated', 30)}")
    print(f"  Pluralize: {Helpers.pluralize(1, 'vulnerability', 'vulnerabilities')} / {Helpers.pluralize(5, 'vulnerability', 'vulnerabilities')}")


if __name__ == "__main__":
    main()
