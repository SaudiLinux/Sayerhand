#!/usr/bin/env python3
"""
وحدة فحص المنافذ - Port Scanner Module
Silver-hand Penetration Testing Platform

Developer: SayerLinux
Email: SayerLinux1@gmail.com
"""

import socket
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Optional, Any
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.colors import Colors


class PortScanner:
    """
    فئة فحص المنافذ
    """
    
    def __init__(self, timeout: int = 3, threads: int = 100):
        self.timeout = timeout
        self.threads = threads
        self.open_ports = []
        self.results = {}
        self.colors = Colors()
        self.common_services = {
            21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
            80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
            3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 5900: "VNC",
            6379: "Redis", 8080: "HTTP-Proxy", 8443: "HTTPS-Alt", 9200: "Elasticsearch",
            27017: "MongoDB"
        }
    
    def scan_port(self, target: str, port: int) -> Optional[Dict[str, Any]]:
        """
        فحص منفذ واحد
        """
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((target, port))
            
            if result == 0:
                service = self.common_services.get(port, "Unknown")
                
                # محاولة الحصول على البانر
                banner = ""
                try:
                    sock.settimeout(2)
                    banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
                except:
                    pass
                
                sock.close()
                
                return {
                    'port': port,
                    'state': 'open',
                    'service': service,
                    'banner': banner[:200] if banner else ""
                }
            
            sock.close()
            return None
            
        except Exception as e:
            return None
    
    def scan_ports(self, target: str, ports: List[int]) -> List[Dict[str, Any]]:
        """
        فحص قائمة من المنافذ
        """
        open_ports = []
        completed = 0
        total = len(ports)
        
        print(f"{self.colors.CYAN}[*] Scanning {total} ports on {target}...{self.colors.RESET}")
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            future_to_port = {executor.submit(self.scan_port, target, port): port for port in ports}
            
            for future in as_completed(future_to_port):
                completed += 1
                port = future_to_port[future]
                
                # عرض التقدم
                if completed % 100 == 0 or completed == total:
                    percent = (completed / total) * 100
                    print(f"{self.colors.DIM}[{completed}/{total}] {percent:.1f}%{self.colors.RESET}", end='\r')
                
                try:
                    result = future.result()
                    if result:
                        open_ports.append(result)
                        service = result['service']
                        banner = result['banner'][:50] + "..." if len(result['banner']) > 50 else result['banner']
                        banner_str = f" - {banner}" if banner else ""
                        print(f"\n{self.colors.GREEN}[+] Open: {result['port']}/tcp - {service}{banner_str}{self.colors.RESET}")
                except Exception as e:
                    pass
        
        print(f"\n{self.colors.CYAN}[*] Scan completed. Found {len(open_ports)} open ports.{self.colors.RESET}")
        
        # ترتيب النتائج حسب رقم المنفذ
        open_ports.sort(key=lambda x: x['port'])
        
        return open_ports
    
    def get_results_summary(self) -> Dict[str, Any]:
        """
        الحصول على ملخص النتائج
        """
        return {
            'total_scanned': len(self.results.get('scanned_ports', [])),
            'open_ports': len(self.open_ports),
            'services': list(set([p['service'] for p in self.open_ports])),
            'results': self.open_ports
        }


def main():
    """
    الدالة الرئيسية لبدء الأداة
    """
    try:
        from config.settings import Settings
        from utils.colors import Colors
        
        settings = Settings()
        colors = Colors()
        
        # عرض الشعار
        banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ███████╗██╗██╗     ██╗   ██╗███████╗██████╗     ██╗  ██╗ █████╗ ███╗   ██╗║
║   ██╔════╝██║██║     ██║   ██║██╔════╝██╔══██╗    ██║  ██║██╔══██╗████╗  ██║║
║   ███████╗██║██║     ██║   ██║█████╗  ██████╔╝    ███████║███████║██╔██╗ ██║║
║   ╚════██║██║██║     ██║   ██║██╔══╝  ██╔══██╗    ██╔══██║██╔══██║██║╚██╗██║║
║   ███████║██║███████╗╚██████╔╝███████╗██║  ██║    ██║  ██║██║  ██║██║ ╚████║║
║   ╚══════╝╚═╝╚══════╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝    ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        print(colors.BLUE + banner + colors.RESET)
        print(colors.CYAN + "  Silver-hand - Ethical Penetration Testing Platform v1.0.0" + colors.RESET)
        print(colors.CYAN + "  Developer: SayerLinux | Email: SayerLinux1@gmail.com" + colors.RESET)
        print(colors.YELLOW + "\n  ⚠️  WARNING: For Authorized Security Testing Only! ⚠️" + colors.RESET)
        print(colors.RED + "  Using this tool on systems without explicit permission is ILLEGAL.\n" + colors.RESET)
        
        print(colors.GREEN + "[+] Silver-hand initialized successfully!" + colors.RESET)
        print(colors.CYAN + "[*] Type 'python silver_hand.py' to start the interactive menu." + colors.RESET)
        print(colors.CYAN + "[*] Or use: python -m silver_hand --help for command line options.\n" + colors.RESET)
        
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}[!] Interrupted by user{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}[!] An error occurred: {str(e)}{Colors.RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()
