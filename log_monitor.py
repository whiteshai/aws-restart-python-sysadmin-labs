#!/usr/bin/env python3
"""log_monitor.py - Analisa arquivos de log e retorna código de saída não-zero se erros excederem o limite."""

import argparse
import sys
from collections import Counter
from pathlib import Path


LEVELS = ("CRITICAL", "ERROR", "WARNING", "INFO")


def analyze_log(file_path: Path) -> tuple[Counter, list[str]]:
    counts: Counter = Counter()
    error_lines: list[str] = []

    with file_path.open("r", encoding="utf-8", errors="replace") as handle:
        for line_num, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            upper = line.upper()
            for level in LEVELS:
                if level in upper:
                    counts[level] += 1
                    if level in ("CRITICAL", "ERROR"):
                        error_lines.append(f"L{line_num}: {line}")
                    break

    return counts, error_lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Monitor de severidade em logs.")
    parser.add_argument("--file", required=True, help="Caminho do arquivo de log.")
    parser.add_argument("--max-errors", type=int, default=5, help="Limite máximo de erros aceitável.")
    args = parser.parse_args()

    log_path = Path(args.file)
    if not log_path.is_file():
        print(f"[ERRO] Arquivo não encontrado: {log_path}", file=sys.stderr)
        sys.exit(2)

    counts, error_lines = analyze_log(log_path)
    total_errors = counts["CRITICAL"] + counts["ERROR"]

    print(f"=== Resumo de Log: {log_path.name} ===")
    for level in LEVELS:
        print(f"  {level:<8}: {counts[level]}")

    if error_lines:
        print("\nÚltimos eventos de erro:")
        for entry in error_lines[-5:]:
            print(f"  - {entry}")

    if total_errors > args.max_errors:
        print(f"\n[ALERTA] Total de erros ({total_errors}) acima do limite ({args.max_errors}).")
        sys.exit(1)

    print("\n[OK] Volume de erros dentro do limite configurado.")


if __name__ == "__main__":
    main()
