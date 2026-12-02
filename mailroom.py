from pathlib import Path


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
