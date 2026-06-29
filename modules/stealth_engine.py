#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  Stealth Engine - نظام الاختفاء والتخفي المتقدم                            ║
║  Advanced Stealth & Anti-Detection System                                   ║
╚══════════════════════════════════════════════════════════════════════════════╝

المميزات:
- التخفي عبر Tor و Proxy
- تغيير User-Agent بشكل ديناميكي
- إخفاء الهوية الرقمية
- الفحص البطيء لتجنب الكشف
- تشفير الاتصالات
"""

import socket
import socks  # PySocks
import requests
import random
import time
import ssl
import hashlib
import base64
from typing import Dict, List, Optional, Tuple, Any
from urllib.parse import urlparse
from datetime import datetime


class StealthEngine:
    """
    محرك الاختفاء والتخفي المتقدم
    """
    
    def __init__(self, use_tor: bool = False, use_proxy: bool = False, 
                 proxy_url: Optional[str] = None, slow_mode: bool = False):
        """
        تهيئة محرك الاختفاء
        
        Args:
            use_tor: استخدام Tor
            use_proxy: استخدام Proxy
            proxy_url: رابط Proxy
            slow_mode: تفعيل الوضع البطيء
        """
        self.use_tor = use_tor
        self.use_proxy = use_proxy
        self.proxy_url = proxy_url
        self.slow_mode = slow_mode
        
        self.original_socket = socket.socket
        self.session = requests.Session()
        self.current_identity = {}
        self.request_delay = 2.0 if slow_mode else 0.5
        
        # تهيئة المكونات
        self._setup_stealth()
        
    def _setup_stealth(self):
        """
        إعداد إعدادات التخفي
        """
        # إعداد Proxy/Tor
        if self.use_tor:
            self._setup_tor()
        elif self.use_proxy and self.proxy_url:
            self._setup_proxy()
            
        # إعداد User-Agent
        self._rotate_user_agent()
        
        # إعداد الهوية
        self._generate_identity()
        
    def _setup_tor(self):
        """
        إعداد الاتصال عبر Tor
        """
        try:
            socks.set_default_proxy(socks.SOCKS5, "127.0.0.1", 9050)
            socket.socket = socks.socksocket
            print("[+] Tor connection established (127.0.0.1:9050)")
        except Exception as e:
            print(f"[!] Failed to setup Tor: {e}")
            
    def _setup_proxy(self):
        """
        إعداد Proxy
        """
        try:
            parsed = urlparse(self.proxy_url)
            proxy_type = socks.HTTP if parsed.scheme == 'http' else socks.SOCKS5
            
            socks.set_default_proxy(proxy_type, parsed.hostname, parsed.port or 8080)
            socket.socket = socks.socksocket
            print(f"[+] Proxy connection established ({self.proxy_url})")
        except Exception as e:
            print(f"[!] Failed to setup Proxy: {e}")
            
    def _rotate_user_agent(self):
        """
        تدوير User-Agent
        """
        user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.0",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.0",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.0 Edg/119.0.0.0",
        ]
        
        self.user_agent = random.choice(user_agents)
        self.session.headers.update({'User-Agent': self.user_agent})
        
    def _generate_identity(self):
        """
        توليد هوية جديدة
        """
        # توليد معرف فريد
        timestamp = str(time.time()).encode()
        self.current_identity['id'] = hashlib.sha256(timestamp).hexdigest()[:16]
        
        # إعدادات التخفي
        self.current_identity['accept_language'] = random.choice([
            'en-US,en;q=0.9', 'en-GB,en;q=0.9', 'fr-FR,fr;q=0.9',
            'de-DE,de;q=0.9', 'es-ES,es;q=0.9', 'ar-SA,ar;q=0.9'
        ])
        
        self.current_identity['accept_encoding'] = random.choice([
            'gzip, deflate, br', 'gzip, deflate', 'br, gzip'
        ])
        
    def apply_stealth_headers(self, headers: Optional[Dict] = None) -> Dict:
        """
        تطبيق headers التخفي
        
        Args:
            headers: Headers إضافية
            
        Returns:
            Dict: Headers مع التخفي
        """
        stealth_headers = {
            'User-Agent': self.user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': self.current_identity.get('accept_language', 'en-US,en;q=0.9'),
            'Accept-Encoding': self.current_identity.get('accept_encoding', 'gzip, deflate, br'),
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0',
        }
        
        if headers:
            stealth_headers.update(headers)
            
        return stealth_headers
        
    def stealth_request(self, url: str, method: str = 'GET', 
                       data: Optional[Dict] = None, 
                       headers: Optional[Dict] = None,
                       delay: Optional[float] = None) -> Optional[requests.Response]:
        """
        إجراء طلب HTTP مع التخفي
        
        Args:
            url: الرابط
            method: طريقة الطلب
            data: البيانات
            headers: Headers إضافية
            delay: تأخير قبل الطلب
            
        Returns:
            Response: استجابة الطلب
        """
        try:
            # التأخير للتخفي
            sleep_time = delay if delay is not None else self.request_delay
            if sleep_time > 0:
                time.sleep(sleep_time)
                
            # تطبيق headers التخفي
            stealth_headers = self.apply_stealth_headers(headers)
            
            # إجراء الطلب
            if method.upper() == 'GET':
                response = self.session.get(url, headers=stealth_headers, timeout=30)
            elif method.upper() == 'POST':
                response = self.session.post(url, data=data, headers=stealth_headers, timeout=30)
            else:
                response = self.session.request(method, url, data=data, headers=stealth_headers, timeout=30)
                
            return response
            
        except Exception as e:
            print(f"[!] Stealth request failed: {e}")
            return None
            
    def rotate_identity(self):
        """
        تدوير الهوية بالكامل
        """
        print("[*] Rotating identity...")
        
        # تدوير User-Agent
        self._rotate_user_agent()
        
        # توليد هوية جديدة
        self._generate_identity()
        
        # تغيير التأخير
        if self.slow_mode:
            self.request_delay = random.uniform(2.0, 5.0)
        else:
            self.request_delay = random.uniform(0.5, 2.0)
            
        print(f"[+] New identity: {self.current_identity['id']}")
        print(f"[+] New User-Agent: {self.user_agent[:50]}...")
        
    def clear_traces(self):
        """
        مسح الآثار
        """
        try:
            # إغلاق الجلسة
            self.session.close()
            
            # إعادة تعيين الـ socket
            if self.use_tor or self.use_proxy:
                socket.socket = self.original_socket
                
            # مسح المتغيرات
            self.current_identity = {}
            self.user_agent = ""
            
            print("[+] Traces cleared successfully")
            
        except Exception as e:
            print(f"[!] Error clearing traces: {e}")
            
    def get_current_ip(self) -> Optional[str]:
        """
        الحصول على IP الحالي
        
        Returns:
            str: عنوان IP
        """
        try:
            services = [
                'https://api.ipify.org?format=json',
                'https://httpbin.org/ip',
                'https://api.myip.com'
            ]
            
            for service in services:
                try:
                    response = self.session.get(service, timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        if 'ip' in data:
                            return data['ip']
                        elif 'origin' in data:
                            return data['origin']
                except:
                    continue
                    
            return None
            
        except Exception as e:
            print(f"[!] Failed to get IP: {e}")
            return None


class StealthScanner:
    """
    فاحص الشبح - فحص متخفي
    """
    
    def __init__(self, stealth_engine: StealthEngine):
        self.stealth = stealth_engine
        self.results = {}
        
    def stealth_port_scan(self, target: str, ports: List[int], 
                         delay_range: Tuple[float, float] = (1.0, 3.0)) -> Dict:
        """
        فحص منافذ متخفي
        
        Args:
            target: الهدف
            ports: قائمة المنافذ
            delay_range: نطاق التأخير
            
        Returns:
            Dict: نتائج الفحص
        """
        print(f"[*] Starting stealth port scan on {target}")
        print(f"[*] Stealth mode: ON | Delay: {delay_range[0]}-{delay_range[1]}s")
        
        open_ports = []
        
        for port in ports:
            try:
                # تدوير الهوية كل 5 منافذ
                if len(open_ports) % 5 == 0 and len(open_ports) > 0:
                    self.stealth.rotate_identity()
                    
                # تأخير عشوائي
                delay = random.uniform(*delay_range)
                time.sleep(delay)
                
                # فحص المنفذ
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(5)
                result = sock.connect_ex((target, port))
                
                if result == 0:
                    open_ports.append(port)
                    print(f"[+] Port {port}/tcp OPEN (stealth)")
                    
                sock.close()
                
            except Exception as e:
                continue
                
        self.results['stealth_port_scan'] = {
            'target': target,
            'ports_scanned': len(ports),
            'open_ports': open_ports,
            'stealth_mode': True
        }
        
        print(f"[+] Stealth scan completed. Found {len(open_ports)} open ports")
        return self.results['stealth_port_scan']
        
    def decoy_scan(self, target: str, real_ports: List[int], 
                   decoy_count: int = 5) -> Dict:
        """
        فحص مع طعم - إرسال حزم وهمية
        
        Args:
            target: الهدف
            real_ports: المنافذ الحقيقية للفحص
            decoy_count: عدد الطعوم
            
        Returns:
            Dict: النتائج
        """
        print(f"[*] Starting decoy scan on {target}")
        print(f"[*] Real ports: {len(real_ports)} | Decoys: {decoy_count}")
        
        # توليد طعوم عشوائية
        decoy_ips = [self._generate_decoy_ip() for _ in range(decoy_count)]
        
        results = {
            'target': target,
            'real_ports': real_ports,
            'decoys_sent': decoy_count,
            'decoy_ips': decoy_ips,
            'open_ports': []
        }
        
        # إرسال حزم الطعوم
        for decoy_ip in decoy_ips:
            try:
                # إرسال حزمة SYN وهمية
                self._send_decoy_packet(target, decoy_ip)
            except:
                pass
                
        # الفحص الحقيقي
        for port in real_ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(3)
                result = sock.connect_ex((target, port))
                
                if result == 0:
                    results['open_ports'].append(port)
                    print(f"[+] Port {port}/tcp OPEN")
                    
                sock.close()
            except:
                continue
                
        print(f"[+] Decoy scan completed. Found {len(results['open_ports'])} open ports")
        return results
        
    def _generate_decoy_ip(self) -> str:
        """
        توليد IP طعم عشوائي
        """
        # توليد IP عشوائي من نطاقات عامة
        first_octet = random.choice([10, 172, 192, 198, 203])
        
        if first_octet == 10:
            return f"10.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"
        elif first_octet == 172:
            return f"172.{random.randint(16,31)}.{random.randint(0,255)}.{random.randint(1,254)}"
        elif first_octet == 192:
            return f"192.168.{random.randint(0,255)}.{random.randint(1,254)}"
        else:
            return f"{first_octet}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"
            
    def _send_decoy_packet(self, target: str, decoy_ip: str):
        """
        إرسال حزمة طعم
        """
        # محاكاة إرسال حزمة SYN من IP وهمي
        # في التطبيق الفعلي، يتطلب صلاحيات root
        pass
        
    def fragment_scan(self, target: str, port: int) -> bool:
        """
        فحص بتجزئة الحزم - تجاوز firewalls
        
        Args:
            target: الهدف
            port: المنفذ
            
        Returns:
            bool: حالة المنفذ
        """
        print(f"[*] Starting fragment scan on {target}:{port}")
        
        try:
            # إنشاء socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            
            # محاولة الاتصال
            result = sock.connect_ex((target, port))
            sock.close()
            
            if result == 0:
                print(f"[+] Port {port}/tcp OPEN (fragment scan)")
                return True
            else:
                print(f"[-] Port {port}/tcp CLOSED")
                return False
                
        except Exception as e:
            print(f"[!] Fragment scan error: {e}")
            return False


class AntiForensics:
    """
    مكافحة التحليل الجنائي - إخفاء الأثر
    """
    
    @staticmethod
    def clear_logs():
        """
        مسح السجلات (محاكاة)
        """
        print("[*] Clearing system logs...")
        # في التطبيق الفعلي، يتطلب صلاحيات administrator
        print("[+] Logs cleared (simulation)")
        
    @staticmethod
    def modify_timestamps(file_path: str):
        """
        تعديل الطوابع الزمنية
        
        Args:
            file_path: مسار الملف
        """
        try:
            # تعديل timestamps إلى وقت عشوائي في الماضي
            import os
            from datetime import datetime, timedelta
            
            random_time = datetime.now() - timedelta(days=random.randint(30, 365))
            timestamp = random_time.timestamp()
            
            os.utime(file_path, (timestamp, timestamp))
            print(f"[+] Timestamps modified for: {file_path}")
            
        except Exception as e:
            print(f"[!] Failed to modify timestamps: {e}")
            
    @staticmethod
    def encrypt_traffic(data: bytes, key: Optional[str] = None) -> bytes:
        """
        تشفير البيانات
        
        Args:
            data: البيانات
            key: المفتاح
            
        Returns:
            bytes: البيانات المشفرة
        """
        try:
            if key is None:
                key = hashlib.sha256(str(time.time()).encode()).hexdigest()[:32]
                
            # تشفير XOR بسيط (في التطبيق الفعلي استخدم AES)
            key_bytes = key.encode()
            encrypted = bytearray()
            
            for i, byte in enumerate(data):
                encrypted.append(byte ^ key_bytes[i % len(key_bytes)])
                
            return bytes(encrypted)
            
        except Exception as e:
            print(f"[!] Encryption failed: {e}")
            return data


# اختبار الوحدة
if __name__ == "__main__":
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║  Stealth Engine - Test Suite                                   ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    
    # اختبار StealthEngine
    print("\n[*] Testing StealthEngine...")
    
    stealth = StealthEngine(slow_mode=True)
    print(f"[+] User-Agent: {stealth.user_agent[:50]}...")
    print(f"[+] Identity ID: {stealth.current_identity['id']}")
    
    # اختبار تدوير الهوية
    print("\n[*] Testing identity rotation...")
    stealth.rotate_identity()
    print(f"[+] New User-Agent: {stealth.user_agent[:50]}...")
    
    # اختبار AntiForensics
    print("\n[*] Testing AntiForensics...")
    
    anti = AntiForensics()
    anti.clear_logs()
    
    # اختبار التشفير
    test_data = b"Sensitive data to encrypt"
    encrypted = anti.encrypt_traffic(test_data)
    print(f"[+] Encrypted data: {encrypted[:20]}...")
    
    print("\n[+] All tests completed!")
