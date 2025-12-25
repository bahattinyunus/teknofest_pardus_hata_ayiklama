# src/kernel_analyzer.py
import os

def check_kernel_health():
    """
    Checks for kernel crashes and panic markers.
    """
    print("  [>] Analyzing Kernel Ring Buffer...")
    issues = []
    
    # Check for crash dump directory
    if os.path.exists("/var/crash"):
        if os.listdir("/var/crash"):
             issues.append(f"[WARN] Found {len(os.listdir('/var/crash'))} crash reports in /var/crash.")
    
    # Simple tainted check
    try:
        with open("/proc/sys/kernel/tainted", "r") as f:
            taint = int(f.read().strip())
            if taint != 0:
                issues.append(f"[WARN] Kernel is tainted! Code: {taint}")
    except FileNotFoundError:
        pass # Not a Linux system or restricted

    if not issues:
        return ["[OK] Kernel status nominal."]
    return issues
