#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pars-Analiz: System Doctor v1.0
Author: Bahattin Yunus Çetin
Description: A placeholder diagnostic tool for Pardus systems.
"""

import time
import sys
import random

def print_banner():
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   ██████╗  █████╗ ██████╗ ███████╗    █████╗ ███╗   ██╗     ║
    ║   ██╔══██╗██╔══██╗██╔══██╗██╔════╝   ██╔══██╗████╗  ██║     ║
    ║   ██████╔╝███████║██████╔╝███████╗   ███████║██╔██╗ ██║     ║
    ║   ██╔═══╝ ██╔══██║██╔══██╗╚════██║   ██╔══██║██║╚██╗██║     ║
    ║   ██║     ██║  ██║██║  ██║███████║██╗██║  ██║██║ ╚████║     ║
    ║   ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝     ║
    ║                                                               ║
    ║           SYSTEM DIAGNOSTIC & FORENSICS SUITE                 ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)


# Import Core Modules
try:
    from src import log_sentry
    from src import dependency_tracer
    from src import kernel_analyzer
    from src import reporter
except ImportError:
    # Fallback for when running without src in pythonpath
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from src import log_sentry
    from src import dependency_tracer
    from src import kernel_analyzer
    from src import reporter

def main():
    print_banner()
    print("Initializing Pars-Analiz Core Systems...\n")
    
    # Initialize Reporter
    rpt = reporter.ParsReporter()
    
    # 1. Check Dependencies
    print("[*] Module: Dependency Tracer")
    results = dependency_tracer.check_dependencies()
    rpt.add_result("Dependency Tracer", results)
    for res in results:
        print(f"    {res}")
    print("")

    # 2. Check Kernel
    print("[*] Module: Kernel Neural Net")
    results = kernel_analyzer.check_kernel_health()
    rpt.add_result("Kernel Neural Net", results)
    for res in results:
        print(f"    {res}")
    print("")

    # 3. Check Logs
    print("[*] Module: Log Sentry")
    results = log_sentry.scan_logs()
    rpt.add_result("Log Sentry", results)
    for res in results:
        print(f"    {res}")
    print("")

    # Generate Report
    report_path = rpt.generate_report()
    
    print("\n[+] System Scan Complete.")
    print(f"    Report generated at: {report_path}")

if __name__ == "__main__":
    main()
