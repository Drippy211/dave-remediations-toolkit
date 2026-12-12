#!/usr/bin/env python3
"""Basic Ubuntu system health check: disk, memory, and CPU load."""
import os
import shutil

DISK_WARN = 80   # percent
MEM_WARN = 85    # percent


def disk_usage_percent(path="/"):
    total, used, _free = shutil.disk_usage(path)
    return used / total * 100


def memory_usage_percent():
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            key, value = line.split(":", 1)
            info[key] = int(value.split()[0])  # values are in kB
    total = info["MemTotal"]
    available = info["MemAvailable"]
    return (total - available) / total * 100


def status(value, threshold):
    return "WARN" if value >= threshold else "OK"


def main():
    disk = disk_usage_percent()
    mem = memory_usage_percent()
    load1, load5, load15 = os.getloadavg()
    cores = os.cpu_count()

    print(f"[{status(disk, DISK_WARN)}] Disk (/): {disk:.1f}% used")
    print(f"[{status(mem, MEM_WARN)}] Memory: {mem:.1f}% used")
    print(f"[{status(load1, cores)}] Load average: {load1:.2f} {load5:.2f} {load15:.2f} ({cores} cores)")


if __name__ == "__main__":
    main()
