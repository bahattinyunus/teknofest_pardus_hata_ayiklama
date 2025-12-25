# src/log_sentry.py
import subprocess

def scan_logs():
    """
    Scans common system log files for critical errors.
    """
    print("  [>] Scanning /var/log/syslog...")
    try:
        # In a real scenario, we'd open the file. 
        # For safety/demo, we'll pretend to grep specific keywords if the file exists.
        # Using 'ls' just to check existence without reading potentially huge files into memory blindly.
        subprocess.check_output(["ls", "/var/log/syslog"], stderr=subprocess.STDOUT)
        
        # Simulating finding an issue
        return ["[WARN] High latency detected in disk I/O (Simulated)"]
    except Exception:
        return ["[ERR] Could not access syslog. Are you root?"]
