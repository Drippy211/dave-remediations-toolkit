#!/usr/bin/env python3
"""Ubuntu health check: disk, memory, and CPU load."""
import argparse
import json
import os
import shutil
import sys


def disk_usage_percent(path="/"):
    total, used, _free = shutil.disk_usage(path)
    return used / total * 100


def memory_usage_percent():
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            key, value = line.split(":", 1)
            info[key] = int(value.split()[0])  # values are in kB
    return (info["MemTotal"] - info["MemAvailable"]) / info["MemTotal"] * 100


def evaluate(value, threshold):
    return "WARN" if value >= threshold else "OK"


def collect(disk_warn, mem_warn, path="/"):
    disk = disk_usage_percent(path)
    mem = memory_usage_percent()
    load1, load5, load15 = os.getloadavg()
    cores = os.cpu_count() or 1
    return {
        "disk": {"path": path, "percent": round(disk, 1),
                 "threshold": disk_warn, "status": evaluate(disk, disk_warn)},
        "memory": {"percent": round(mem, 1),
                   "threshold": mem_warn, "status": evaluate(mem, mem_warn)},
        "load": {"load1": round(load1, 2), "load5": round(load5, 2),
                 "load15": round(load15, 2), "cores": cores,
                 "threshold": cores, "status": evaluate(load1, cores)},
    }


def print_report(results):
    d, m, l = results["disk"], results["memory"], results["load"]
    print(f"[{d['status']}] Disk ({d['path']}): {d['percent']:.1f}% used (warn at {d['threshold']:.0f}%)")
    print(f"[{m['status']}] Memory: {m['percent']:.1f}% used (warn at {m['threshold']:.0f}%)")
    print(f"[{l['status']}] Load: {l['load1']} {l['load5']} {l['load15']} ({l['cores']} cores)")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Basic health check for Ubuntu/Linux systems.")
    parser.add_argument("--disk-warn", type=float, default=80.0, help="disk usage %% that triggers WARN (default 80)")
    parser.add_argument("--mem-warn", type=float, default=85.0, help="memory usage %% that triggers WARN (default 85)")
    parser.add_argument("--path", default="/", help="filesystem path to check (default /)")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    results = collect(args.disk_warn, args.mem_warn, args.path)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_report(results)
    return 1 if any(r["status"] == "WARN" for r in results.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
