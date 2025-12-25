# src/dependency_tracer.py
import subprocess

def check_dependencies():
    """
    Checks for broken packages using dpkg.
    """
    print("  [>] Auditing package database...")
    try:
        # dpkg --audit returns 0 if all clean
        subprocess.check_call(["dpkg", "--audit"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return ["[OK] APT/DPKG database is healthy."]
    except FileNotFoundError:
        return ["[ERR] 'dpkg' command not found. Is this a Debian-based system?"]
    except subprocess.CalledProcessError:
        return ["[CRITICAL] Broken packages detected! Run 'apt-get install -f'."]
