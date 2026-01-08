import os
import curses
from modules.recon import passive_recon
from modules.network import local_scan, cidr_scan, port_scan
from modules.cms_waf import detect_cms, detect_waf
from modules.owasp_headers import check_headers
from modules.owasp_top10 import passive_owasp_scan
from modules.fingerprint import os_fingerprint
from modules.quiz import start_quiz
from modules.certification import certification_test
from modules.dashboard import dashboard
from modules.report_html import generate_html
from modules.report_json import export_json
from core.remote_plugins import fetch_plugin

def menu():
    while True:
        os.system("clear")
        print("""
EH FRAMEWORK - TERMUX
1  Recon passive
2  Scan réseau local
3  Scan CIDR
4  Port scan
5  CMS / WAF
6  OWASP headers
7  OWASP Top10 passif
8  Fingerprint OS
9  Dashboard TUI
10 Quiz
11 Certification
12 Export HTML
13 Export JSON
14 Plugin distant
0  Exit
""")
        c = input("Choice: ").strip()

        if c == "1": passive_recon()
        elif c == "2": local_scan()
        elif c == "3": cidr_scan(input("CIDR: ").strip())
        elif c == "4": port_scan()
        elif c == "5":
            u=input("URL: ").strip()
            print("CMS:", detect_cms(u))
            print("WAF Headers:", detect_waf(u))
        elif c == "6": print(check_headers(input("URL: ").strip()))
        elif c == "7": print(passive_owasp_scan(input("URL: ").strip()))
        elif c == "8": print(os_fingerprint(input("Host: ").strip()))
        elif c == "9": curses.wrapper(dashboard)
        elif c == "10": start_quiz()
        elif c == "11": certification_test()
        elif c == "12": generate_html({"status":"ok"})
        elif c == "13": export_json({"status":"ok"})
        elif c == "14": print(fetch_plugin(input("Plugin URL: ").strip()))
        elif c == "0": break
        else: print("Choix invalide !")

        input("\nAppuyez sur ENTER pour continuer...")
