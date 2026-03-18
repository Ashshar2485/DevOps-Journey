import platform
import os

def get_os_info():
    print("=" * 40)
    print("SYSTEM INFORMATION REPORT")
    print("=" * 40)
    print(f"OS: {platform.system()}")
    print(f"OS Version: {platform.version()}")
    print(f"Machine: {platform.machine()}")
    print(f"Processor: {platform.processor()}")
    print(f"Hostname: {platform.node()}")

def get_python_info():
    print("\n" + "=" * 40)
    print("PYTHON INFORMATION")
    print("=" * 40)
    print(f"Python Version: {platform.python_version()}")
    print(f"Python Location: {os.sys.executable}")

def save_report():
    report = f"""
SYSTEM REPORT
=============
OS: {platform.system()}
OS Version: {platform.version()}
Machine: {platform.machine()}
Processor: {platform.processor()}
Hostname: {platform.node()}
Python Version: {platform.python_version()}
"""
    with open("system_report.txt", "w") as f:
        f.write(report)
    print("\nReport saved to system_report.txt")

if __name__ == "__main__":
    get_os_info()
    get_python_info()
    save_report()