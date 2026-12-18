"""Подсчитать строки простого журнала по уровню."""

import argparse
from collections import Counter
from pathlib import Path

LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


def summarize(path: Path) -> tuple[Counter, int]:
    counts = Counter()
    other = 0
    with path.open(encoding="utf-8-sig") as file:
        for line in file:
            words = line.split(maxsplit=1)
            if not words:
                continue
            level = words[0].strip("[]:").upper()
            if level in LEVELS:
                counts[level] += 1
            else:
                other += 1
    return counts, other


def main() -> None:
    parser = argparse.ArgumentParser(description="Сводка по уровням журнала")
    parser.add_argument("file", type=Path, metavar="ЖУРНАЛ")
    args = parser.parse_args()
    try:
        counts, other = summarize(args.file)
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Не удалось прочитать журнал: {exc}\n")
    for level in LEVELS:
        print(f"{level}: {counts[level]}")
    print(f"Без уровня: {other}")
    print(f"Всего записей: {sum(counts.values()) + other}")


if __name__ == "__main__":
    main()
