#!/usr/bin/env python3
"""
وحدة فحص الشبكة - Network Scanner Module
Silver-hand Penetration Testing Platform

Developer: SayerLinux
Email: SayerLinux1@gmail.com
"""

import socket
import struct
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Optional, Any, Tuple
import ipaddress
import subprocess
import platform
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.colors import Colors


class NetworkScanner:
    """
    فئة فحص الشبكة
    """
    
    def __init__(self, timeout: int = 2, threads: int = 50):
        self.timeout = timeout
        self.threads = threads
        self.colors = Colors()
        self.discovered_hosts = []
        
    def ping_host(self, ip: str) -> Optional[Dict[str, Any]]:
        """
        اختبار ping لعنوان IP
        
        Args:
            ip: عنوان IP
            
        Returns:
            معلومات المضيف إذا كان متصلاً، None خلاف ذلك
        """
        try:
            # استخدام ping النظامي
            system = platform.system().lower()
            
            if system == "windows":
                cmd = ["ping", "-n", "1", "-w", str(self.timeout * 1000), ip]
            else:
                cmd = ["ping", "-c", "1", "-W", str(self.timeout), ip]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return {
                    'ip': ip,
                    'status': 'up',
                    'hostname': self._get_hostname(ip)
                }
            
            return None
            
        except Exception as e:
            return None
    
    def _get_hostname(self, ip: str) -> str:
        """
        الحصول على اسم المضيف لعنوان IP
        """
        try:
            hostname, _, _ = socket.gethostbyaddr(ip)
            return hostname
        except:
            return ""
    
    def scan_network(self, network: str) -> List[Dict[str, Any]]:
        """
        فحص شبكة كاملة
        
        Args:
            network: نطاق الشبكة (مثال: 192.168.1.0/24)
            
        Returns:
            قائمة بالمضيفين المكتشفين
        """
        try:
            net = ipaddress.ip_network(network, strict=False)
            hosts = list(net.hosts())
            
            print(f"{self.colors.CYAN}[*] Scanning network: {network}{self.colors.RESET}")
            print(f"{self.colors.CYAN}[*] Total hosts to scan: {len(hosts)}{self.colors.RESET}\n")
            
            discovered = []
            completed = 0
            
            with ThreadPoolExecutor(max_workers=self.threads) as executor:
                future_to_ip = {executor.submit(self.ping_host, str(ip)): str(ip) for ip in hosts}
                
                for future in as_completed(future_to_ip):
                    completed += 1
                    ip = future_to_ip[future]
                    
                    # عرض التقدم
                    if completed % 10 == 0 or completed == len(hosts):
                        percent = (completed / len(hosts)) * 100
                        print(f"{self.colors.DIM}[{completed}/{len(hosts)}] {percent:.1f}%{self.colors.RESET}", end='\r')
                    
                    try:
                        result = future.result()
                        if result:
                            discovered.append(result)
                            hostname_str = f" ({result['hostname']})" if result['hostname'] else ""
                            print(f"\n{self.colors.GREEN}[+] Host up: {result['ip']}{hostname_str}{self.colors.RESET}")
                    except Exception as e:
                        pass
            
            print(f"\n{self.colors.CYAN}[*] Scan completed. Found {len(discovered)} active hosts.{self.colors.RESET}")
            
            self.discovered_hosts = discovered
            return discovered
            
        except ValueError as e:
            print(f"{self.colors.RED}[!] Invalid network address: {e}{self.colors.RESET}")
            return []
        except Exception as e:
            print(f"{self.colors.RED}[!] Error during scan: {e}{self.colors.RESET}")
            return []
    
    def arp_scan(self, interface: str = None) -> List[Dict[str, Any]]:
        """
        فحص ARP للشبكة المحلية (يتطلب صلاحيات root/admin)
        
        Args:
            interface: اسم الواجهة (اختياري)
            
        Returns:
            قائمة بالأجهزة المكتشفة
        """
        print(f"{self.colors.YELLOW}[!] ARP scan requires root/admin privileges{self.colors.RESET}")
        print(f"{self.colors.YELLOW}[!] This feature is not implemented yet{self.colors.RESET}")
        return []
    
    def get_results_summary(self) -> Dict[str, Any]:
        """
        الحصول على ملخص النتائج
        
        Returns:
            قاموس يحتوي على ملخص النتائج
        """
        return {
            'total_discovered': len(self.discovered_hosts),
            'hosts': self.discovered_hosts
        }


if __name__ == "__main__":
    # اختبار الوحدة
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    
    from utils.colors import Colors
    
    colors = Colors()
    print(f"{colors.CYAN}=== Silver-hand Network Scanner ==={colors.RESET}\n")
    
    # اختبار فحص شبكة صغيرة
    scanner = NetworkScanner(timeout=2, threads=50)
    
    # اختبار على localhost
    target = "127.0.0.1/32"
    
    print(f"{colors.CYAN}[*] Testing network scanner on {target}...{colors.RESET}\n")
    
    results = scanner.scan_network(target)
    
    if results:
        print(f"\n{colors.GREEN}[+] Found {len(results)} active hosts:{colors.RESET}")
        for host in results:
            hostname_str = f" ({host['hostname']})" if host['hostname'] else ""
            print(f"  - {host['ip']}{hostname_str}")
    else:
        print(f"\n{colors.YELLOW}[!] No active hosts found{colors.RESET}")
    
    # عرض ملخص
    summary = scanner.get_results_summary()
    print(f"\n{colors.CYAN}=== Scan Summary ==={colors.RESET}")
    print(f"Total Discovered: {summary['total_discovered']}")
