#!/usr/bin/env python3
"""sysadmin_audit.py - Coleta diagnóstico básico de sistema e exporta em JSON."""

import argparse
import datetime
import json
import os
import platform
import shutil
import socket
from pathlib import Path


def collect_system_report(target_path: str = ".") -> dict:
    """Coleta informações do sistema operacional, CPU e uso de disco."""
    disk = shutil.disk_usage(target_path)
    used_percent = round((disk.used / disk.total) * 100, 2) if disk.total else 0.0

    return {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "hostname": socket.gethostname(),
        "os": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python_version": platform.python_version(),
        },
        "cpu_count": os.cpu_count(),
        "disk": {
            "path": str(Path(target_path).resolve()),
            "total_gb": round(disk.total / (1024 ** 3), 2),
            "used_gb": round(disk.used / (1024 ** 3), 2),
            "free_gb": round(disk.free / (1024 ** 3), 2),
            "used_percent": used_percent,
            "status": "WARNING" if used_percent >= 80.0 else "OK",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Auditoria rápida de sistema para SysAdmin/DevOps.")
    parser.add_argument("--path", default=".", help="Caminho para verificar espaço em disco.")
    parser.add_argument("--output", help="Arquivo JSON opcional para salvar o relatório.")
    args = parser.parse_args()

    report = collect_system_report(args.path)
    formatted = json.dumps(report, indent=2, ensure_ascii=False)
    print(formatted)

    if args.output:
        Path(args.output).write_text(formatted, encoding="utf-8")
        print(f"\nRelatório salvo em: {args.output}")


if __name__ == "__main__":
    main()
