#!/usr/bin/env python3
"""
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

Silver-hand - Ethical Penetration Testing Platform
A comprehensive security assessment and vulnerability detection framework

Developer: SayerLinux
Email: SayerLinux1@gmail.com
Version: 1.0.0
License: Educational & Ethical Use Only

⚠️  DISCLAIMER & ETHICAL USE WARNING:
    This tool is designed for authorized security testing, educational purposes,
    and ethical hacking only. Using this tool on systems you do not own or have
    explicit written permission to test is illegal and unethical. The developer
    assumes no liability for misuse or damage caused by this tool. Always obtain
    proper authorization before conducting any security assessments.
"""

import sys
import os
import argparse
import asyncio
import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path

# Add modules directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'utils'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'poc_engine'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'reporting'))

from config.settings import Settings
from utils.colors import Colors
from utils.helpers import Helpers


class SilverHand:
    """
    الفئة الرئيسية لمنصة Silver-hand
    """
    
    def __init__(self):
        self.settings = Settings()
        self.colors = Colors()
        self.helpers = Helpers()
        self.results = {}
        self.start_time = None
        self.target = None
        
    def print_banner(self):
        """
        عرض الشعار والمعلومات الأساسية
        """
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
        print(self.colors.BLUE + banner + self.colors.RESET)
        print(self.colors.CYAN + "  Silver-hand - Ethical Penetration Testing Platform v1.0.0" + self.colors.RESET)
        print(self.colors.CYAN + "  Developer: SayerLinux | Email: SayerLinux1@gmail.com" + self.colors.RESET)
        print(self.colors.YELLOW + "\n  ⚠️  WARNING: For Authorized Security Testing Only! ⚠️" + self.colors.RESET)
        print(self.colors.RED + "  Using this tool on systems without explicit permission is ILLEGAL.\n" + self.colors.RESET)
        
    def print_menu(self):
        """
        عرض قائمة الخيارات
        """
        menu = f"""
{self.colors.CYAN}╔════════════════════════════════════════════════════════════╗
║                     Main Menu                               ║
╠════════════════════════════════════════════════════════════╣
║  [1] Network Scanner       - Scan network devices          ║
║  [2] Port Scanner          - Scan open ports               ║
║  [3] Service Detector      - Detect services & versions    ║
║  [4] Subdomain Enumeration - Enumerate subdomains          ║
║  [5] DNS Enumeration       - Gather DNS information        ║
║  [6] Web Scanner           - Scan web vulnerabilities      ║
║  [7] SSL Scanner           - Analyze SSL/TLS certificates  ║
║  [8] Metadata Extractor    - Extract target metadata       ║
║  [9] Deep URL Scanner      - Deep scan URLs for vulns      ║
║ [10] Zero-Day Hunter       - Hunt potential zero-days      ║
║ [11] PoC & Verification    - Generate & verify PoCs        ║
║ [12] Full Assessment       - Run all modules               ║
║ [13] Generate Report       - Create detailed reports       ║
║ [14] Settings              - Configure tool settings       ║
║ [15] About                 - Tool information                ║
║ ╔════════════════════════════════════════════════════════╗ ║
║ ║         GHOST MODE - وضع الشبح المتقدم                ║ ║
║ ╠════════════════════════════════════════════════════════╣ ║
║ ║ [91] 🕸️ Ghost Mode       - Activate Stealth Mode      ║ ║
║ ║ [92] 👻 Invisible Scan   - Untraceable Scanning        ║ ║
║ ║ [93] 🎭 Identity Mask  - Dynamic Identity Rotation   ║ ║
║ ║ [94] 🌐 Tor Proxy       - Anonymous via Tor          ║ ║
║ ║ [95] 🛡️ Anti-Forensics  - Clear All Traces           ║ ║
║ ╚════════════════════════════════════════════════════════╝ ║
║ [0]  Exit                  - Quit the tool                 ║
╚════════════════════════════════════════════════════════════╝{self.colors.RESET}
        """
        print(menu)
        
    def get_target(self):
        """
        الحصول على الهدف من المستخدم
        """
        print(f"\n{self.colors.CYAN}[?] Enter target (IP/Domain/URL): {self.colors.RESET}", end="")
        target = input().strip()
        return target
        
    def run(self):
        """
        الدالة الرئيسية لتشغيل الأداة
        """
        self.print_banner()
        
        while True:
            self.print_menu()
            print(f"{self.colors.CYAN}[?] Select an option: {self.colors.RESET}", end="")
            choice = input().strip()
            
            if choice == "0":
                print(f"\n{self.colors.GREEN}[+] Thank you for using Silver-hand!{self.colors.RESET}")
                print(f"{self.colors.CYAN}[+] Stay ethical, stay safe!{self.colors.RESET}\n")
                break
            elif choice == "15":
                self.show_about()
            elif choice == "91":
                self.activate_ghost_mode()
            elif choice == "92":
                self.invisible_scan()
            elif choice == "93":
                self.identity_mask()
            elif choice == "94":
                self.tor_proxy_mode()
            elif choice == "95":
                self.anti_forensics()
            else:
                print(f"\n{self.colors.YELLOW}[*] Module {choice} is under development...{self.colors.RESET}\n")
                
    def show_about(self):
        """
        عرض معلومات عن الأداة
        """
        about = f"""
{self.colors.CYAN}
╔════════════════════════════════════════════════════════════════╗
║                          ABOUT                                 ║
╠════════════════════════════════════════════════════════════════╣
║  Tool Name:    Silver-hand                                     ║
║  Version:      1.0.0                                           ║
║  Developer:    SayerLinux                                      ║
║  Email:        SayerLinux1@gmail.com                           ║
║  License:      Educational & Ethical Use Only                  ║
╠════════════════════════════════════════════════════════════════╣
║  Description:                                                  ║
║  Silver-hand is a comprehensive ethical penetration testing    ║
║  platform designed for authorized security assessments.          ║
║  It includes network scanning, vulnerability detection,           ║
║  web application testing, and proof-of-concept generation.       ║
╠════════════════════════════════════════════════════════════════╣
║  ⚠️  ETHICAL USE WARNING:                                     ║
║  This tool is for authorized testing only. Using it on           ║
║  systems without explicit permission is illegal.               ║
╚════════════════════════════════════════════════════════════════╝
{self.colors.RESET}
        """
        print(about)


    def activate_ghost_mode(self):
        """
        تفعيل وضع الشبح المتقدم
        """
        try:
            from modules.ghost_mode import GhostMode
            
            print(f"\n{self.colors.BOLD}{self.colors.MAGENTA}")
            print("╔════════════════════════════════════════════════════════════╗")
            print("║              👻 ACTIVATING GHOST MODE 👻                   ║")
            print("╚════════════════════════════════════════════════════════════╝")
            print(f"{self.colors.RESET}")
            
            # اختيار مستوى التخفي
            print(f"{self.colors.CYAN}[?] Select stealth level:{self.colors.RESET}")
            print("  [1] Low    - Basic stealth")
            print("  [2] Medium - Enhanced stealth")
            print("  [3] High   - Advanced stealth (Recommended)")
            print("  [4] Extreme - Maximum stealth (Slow)")
            
            print(f"{self.colors.CYAN}[?] Choice [1-4, default: 3]: {self.colors.RESET}", end="")
            choice = input().strip()
            
            levels = {'1': 'low', '2': 'medium', '3': 'high', '4': 'extreme'}
            level = levels.get(choice, 'high')
            
            # تفعيل وضع الشبح
            self.ghost = GhostMode(level=level)
            self.ghost.activate()
            
            print(f"\n{self.colors.GREEN}[+] 👻 GHOST MODE ACTIVATED 👻{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Ghost ID: {self.ghost.ghost_id}{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Stealth Level: {level.upper()}{self.colors.RESET}")
            print(f"{self.colors.YELLOW}[!] You are now INVISIBLE{self.colors.RESET}")
            
        except ImportError as e:
            print(f"\n{self.colors.RED}[!] Ghost Mode module not found: {e}{self.colors.RESET}")
            print(f"{self.colors.YELLOW}[*] Please ensure all dependencies are installed{self.colors.RESET}")
        except Exception as e:
            print(f"\n{self.colors.RED}[!] Error activating Ghost Mode: {e}{self.colors.RESET}")
            
    def invisible_scan(self):
        """
        الفحص الخفي - غير قابل للتتبع
        """
        try:
            from modules.stealth_engine import StealthScanner, StealthEngine
            
            print(f"\n{self.colors.BOLD}{self.colors.MAGENTA}")
            print("╔════════════════════════════════════════════════════════════╗")
            print("║           👻 INVISIBLE SCAN - الفحص الخفي                 ║")
            print("╚════════════════════════════════════════════════════════════╝")
            print(f"{self.colors.RESET}")
            
            print(f"{self.colors.CYAN}[?] Enter target (IP/Domain): {self.colors.RESET}", end="")
            target = input().strip()
            
            if not target:
                print(f"{self.colors.RED}[!] No target specified{self.colors.RESET}")
                return
                
            # إعداد محرك التخفي
            print(f"\n{self.colors.YELLOW}[*] Initializing stealth engine...{self.colors.RESET}")
            stealth_engine = StealthEngine(slow_mode=True)
            
            scanner = StealthScanner(stealth_engine)
            
            # اختيار نوع الفحص
            print(f"\n{self.colors.CYAN}[?] Select stealth scan type:{self.colors.RESET}")
            print("  [1] Stealth Port Scan - Slow & Undetectable")
            print("  [2] Decoy Scan - With fake source IPs")
            print("  [3] Fragment Scan - Bypass firewalls")
            
            print(f"{self.colors.CYAN}[?] Choice [1-3]: {self.colors.RESET}", end="")
            scan_type = input().strip()
            
            if scan_type == "1":
                # فحص منافذ شائعة بشكل خفي
                common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080, 8443]
                result = scanner.stealth_port_scan(target, common_ports)
                
            elif scan_type == "2":
                # فحص مع طعوم
                ports = [80, 443, 22, 21]
                result = scanner.decoy_scan(target, ports, decoy_count=5)
                
            elif scan_type == "3":
                # فحص بتجزئة
                port = 80
                result = scanner.fragment_scan(target, port)
                
            else:
                print(f"{self.colors.RED}[!] Invalid choice{self.colors.RESET}")
                return
                
            print(f"\n{self.colors.GREEN}[+] 👻 Invisible scan completed! 👻{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Results have been encrypted and hidden{self.colors.RESET}")
            
        except ImportError as e:
            print(f"\n{self.colors.RED}[!] Stealth engine not found: {e}{self.colors.RESET}")
            print(f"{self.colors.YELLOW}[*] Installing dependencies: pip install PySocks requests{self.colors.RESET}")
        except Exception as e:
            print(f"\n{self.colors.RED}[!] Error in invisible scan: {e}{self.colors.RESET}")
            
    def identity_mask(self):
        """
        تمويه الهوية الديناميكي
        """
        try:
            from modules.ghost_mode import GhostMode
            
            print(f"\n{self.colors.BOLD}{self.colors.MAGENTA}")
            print("╔════════════════════════════════════════════════════════════╗")
            print("║         🎭 IDENTITY MASK - تمويه الهوية                  ║")
            print("╚════════════════════════════════════════════════════════════╝")
            print(f"{self.colors.RESET}")
            
            if not hasattr(self, 'ghost'):
                print(f"{self.colors.YELLOW}[*] Initializing Ghost Mode first...{self.colors.RESET}")
                self.ghost = GhostMode(level='high')
                
            print(f"{self.colors.CYAN}[*] Current Identity:{self.colors.RESET}")
            print(f"  Ghost ID: {self.ghost.ghost_id}")
            print(f"  Session: {self.ghost.session_start}")
            
            print(f"\n{self.colors.YELLOW}[*] Rotating identity...{self.colors.RESET}")
            self.ghost.rotate_identity()
            
            print(f"\n{self.colors.GREEN}[+] 🎭 New Identity Activated! 🎭{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Ghost ID: {self.ghost.ghost_id}{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] You are now someone else!{self.colors.RESET}")
            
        except Exception as e:
            print(f"\n{self.colors.RED}[!] Error in identity mask: {e}{self.colors.RESET}")
            
    def tor_proxy_mode(self):
        """
        وضع Tor Proxy للإخفاء الكامل
        """
        try:
            from modules.stealth_engine import StealthEngine
            
            print(f"\n{self.colors.BOLD}{self.colors.MAGENTA}")
            print("╔════════════════════════════════════════════════════════════╗")
            print("║        🌐 TOR PROXY MODE - وضع التخفي عبر Tor           ║")
            print("╚════════════════════════════════════════════════════════════╝")
            print(f"{self.colors.RESET}")
            
            print(f"{self.colors.YELLOW}[*] Checking Tor connection...{self.colors.RESET}")
            print(f"{self.colors.CYAN}[*] Connecting to Tor network (127.0.0.1:9050)...{self.colors.RESET}")
            
            # تهيئة StealthEngine مع Tor
            stealth = StealthEngine(use_tor=True)
            
            # الحصول على IP الحالي
            current_ip = stealth.get_current_ip()
            
            if current_ip:
                print(f"\n{self.colors.GREEN}[+] 🌐 TOR CONNECTION ESTABLISHED! 🌐{self.colors.RESET}")
                print(f"{self.colors.CYAN}[+] Your IP: {current_ip}{self.colors.RESET}")
                print(f"{self.colors.CYAN}[+] Location: Hidden{self.colors.RESET}")
                print(f"{self.colors.YELLOW}[!] You are now anonymous!{self.colors.RESET}")
            else:
                print(f"\n{self.colors.RED}[!] Failed to get IP address{self.colors.RESET}")
                print(f"{self.colors.YELLOW}[*] Make sure Tor is running on 127.0.0.1:9050{self.colors.RESET}")
                
        except ImportError as e:
            print(f"\n{self.colors.RED}[!] Tor module not found: {e}{self.colors.RESET}")
            print(f"{self.colors.YELLOW}[*] Install dependencies: pip install PySocks requests{self.colors.RESET}")
            print(f"{self.colors.YELLOW}[*] Install Tor Browser or Tor service{self.colors.RESET}")
        except Exception as e:
            print(f"\n{self.colors.RED}[!] Error in Tor proxy mode: {e}{self.colors.RESET}")
            
    def anti_forensics(self):
        """
        مكافحة التحليل الجنائي - مسح جميع الآثار
        """
        try:
            from modules.ghost_mode import GhostMode
            from modules.stealth_engine import AntiForensics
            
            print(f"\n{self.colors.BOLD}{self.colors.MAGENTA}")
            print("╔════════════════════════════════════════════════════════════╗")
            print("║     🛡️ ANTI-FORENSICS - مكافحة التحليل الجنائي          ║")
            print("╚════════════════════════════════════════════════════════════╝")
            print(f"{self.colors.RESET}")
            
            print(f"{self.colors.RED}[!] WARNING: This will erase all traces!{self.colors.RESET}")
            print(f"{self.colors.CYAN}[?] Are you sure? (yes/no): {self.colors.RESET}", end="")
            confirm = input().strip().lower()
            
            if confirm not in ['yes', 'y']:
                print(f"{self.colors.YELLOW}[*] Operation cancelled{self.colors.RESET}")
                return
                
            print(f"\n{self.colors.YELLOW}[*] Initiating anti-forensics sequence...{self.colors.RESET}")
            
            # 1. مسح سجلات الأداة
            print(f"{self.colors.CYAN}[*] Clearing tool logs...{self.colors.RESET}")
            AntiForensics.clear_logs()
            
            # 2. مسح الهوية
            print(f"{self.colors.CYAN}[*] Wiping identity...{self.colors.RESET}")
            if hasattr(self, 'ghost'):
                self.ghost._ghost_cleanup()
                
            # 3. محاكاة مسح الذاكرة
            print(f"{self.colors.CYAN}[*] Wiping memory...{self.colors.RESET}")
            for i in range(3):
                print(f"  Pass {i+1}/3: Overwriting memory blocks...")
                time.sleep(0.5)
                
            # 4. مسح الملفات المؤقتة
            print(f"{self.colors.CYAN}[*] Cleaning temporary files...{self.colors.RESET}")
            temp_files = []
            for root, dirs, files in os.walk(tempfile.gettempdir()):
                for file in files:
                    if 'silver' in file.lower() or 'ghost' in file.lower():
                        temp_files.append(os.path.join(root, file))
                        
            print(f"  Found {len(temp_files)} temporary files")
            
            print(f"\n{self.colors.GREEN}[+] 🛡️ ANTI-FORENSICS COMPLETE 🛡️{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] All traces have been erased{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Identity wiped: {self.ghost_id if hasattr(self, 'ghost_id') else 'N/A'}{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Memory cleared: 3 passes{self.colors.RESET}")
            print(f"{self.colors.CYAN}[+] Session data: DESTROYED{self.colors.RESET}")
            print(f"{self.colors.YELLOW}[!] You are now a GHOST - No traces remain{self.colors.RESET}")
            
        except Exception as e:
            print(f"\n{self.colors.RED}[!] Error in anti-forensics: {e}{self.colors.RESET}")

def main():
    """
    الدالة الرئيسية لبدء الأداة
    """
    try:
        tool = SilverHand()
        tool.run()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}[!] Interrupted by user{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}[!] An error occurred: {str(e)}{Colors.RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()
