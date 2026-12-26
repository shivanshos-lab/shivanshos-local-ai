#!/usr/bin/env python3
"""Read-only Linux resource summary. No hostnames, addresses, serials or raw logs."""
import json
import os
import platform
import shutil
from pathlib import Path

def snapshot(root="/", meminfo="/proc/meminfo"):
    try:
        lines = Path(meminfo).read_text().splitlines()
        ram_kib = next(int(line.split()[1]) for line in lines if line.startswith("MemTotal:"))
        ram_gib = round(ram_kib / 1024**2, 1)
        if ram_gib <= 0:
            ram_gib = None
    except (OSError, StopIteration, ValueError, IndexError):
        ram_gib = None
    try:
        disk_gib = round(shutil.disk_usage(root).free / 1024**3, 1)
    except OSError:
        disk_gib = None
    return {
        "schema_version": 1,
        "platform": platform.system(),
        "architecture": platform.machine(),
        "logical_cpu_count": os.cpu_count(),
        "memory_gib": ram_gib,
        "free_disk_gib_on_checked_filesystem": disk_gib,
        "docker_cli_detected": shutil.which("docker") is not None,
        "nvidia_cli_detected": shutil.which("nvidia-smi") is not None,
    }

if __name__ == "__main__":
    print(json.dumps(snapshot(), indent=2))
