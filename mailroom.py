import sys
from pathlib import Path

PATH = "data/subscribers.csv"


def read_groups(path: str) -> list[str]:
    text = Path(path).read_text(encoding="utf-8")
    groups = []
    for line in text.split("\n"):
        line = line.strip()
        if line == "":
            continue
        group = line.split(",")[3]
        if group != "group":
            groups.append(group)
    return groups


def count_total(path: str) -> int:
    return len(read_groups(path))


def count_by_group(path: str) -> dict[str, int]:
    counts = {}
    for group in read_groups(path):
        counts[group] = counts.get(group, 0) + 1
    return counts


def count_consented(path: str) -> int:
    text = Path(path).read_text(encoding="utf-8")
    count = 0
    for line in text.split("\n"):
        line = line.strip()
        if line == "":
            continue
        consent = line.split(",")[5]
        if consent != "consent" and consent != "":
            count = count + 1
    return count


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
        print("Total:", count_total(PATH))
        counts = count_by_group(PATH)
        for group in counts:
            print(group + ":", counts[group])
        print("Gave consent:", count_consented(PATH))
    else:
        print("Usage: uv run mailroom.py subscribers")
