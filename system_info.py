import platform
import psutil
import socket
from datetime import datetime
import os

def get_basic_system_info():
    info = {}


    info["hostname"] = socket.gethostname()
    info["ip_address"] = socket.gethostbyname(socket.gethostname())


    info["system"] = platform.system()
    info["release"] = platform.release()
    info["version"] = platform.version()


    info["kernel"] = platform.uname().release

    return info


def get_cpu_info():
    info = {}

    info["physical_cores"] = psutil.cpu_count(logical=False)
    info["total_cores"] = psutil.cpu_count(logical=True)
    info["cpu_usage_percent"] = psutil.cpu_percent(interval=1)

    return info

def get_memory_info():
    info = {}

    svmem = psutil.virtual_memory()
    info["total_ram_gb"] = round(svmem.total / (1024**3), 2)
    info["used_ram_gb"] = round(svmem.used / (1024**3), 2)
    info["ram_usage_percent"] = svmem.percent

    return info


def get_disk_info():
    info = {}

    disk = psutil.disk_usage("/")
    info["total_disk_gb"] = round(disk.total / (1024**3), 2)
    info["used_disk_gb"] = round(disk.used / (1024**3), 2)
    info["disk_usage_percent"] = disk.percent

    return info

def generate_report():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    basic_info = get_basic_system_info()
    cpu_info = get_cpu_info()
    mem_info = get_memory_info()
    disk_info = get_disk_info()

    lines = []
    lines.append(f"System Report - {now}")
    lines.append("=" * 40)
    lines.append("")


    lines.append("=== Basic System Info ===")
    for key, value in basic_info.items():
        lines.append(f"{key}: {value}")
    lines.append("")


    lines.append("=== CPU Info ===")
    for key, value in cpu_info.items():
        lines.append(f"{key}: {value}")
    lines.append("")


    lines.append("=== Memory Info ===")
    for key, value in mem_info.items():
        lines.append(f"{key}: {value}")
    lines.append("")


    lines.append("=== Disk Info ===")
    for key, value in disk_info.items():
        lines.append(f"{key}: {value}")
    lines.append("")

    return "\n".join(lines)



def save_report(report_text, filename="system_report.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report_text)

    return os.path.abspath(filename)







if __name__ == "__main__":
    report = generate_report()
    print(report)

    saved_path = save_report(report)
    print(f"\n✅ Raport salvat în fișier: {saved_path}")
