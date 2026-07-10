import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'"\S+\s+(\S+)\s+HTTP/\d(?:\.\d)?"')


def main() -> None:
    path_counts: Counter[str] = Counter()
    first_seen: dict[str, int] = {}
    unique_ips: set[str] = set()
    total_requests = 0

    with LOG_PATH.open(encoding="utf-8") as log_file:
        for line_number, raw_line in enumerate(log_file):
            line = raw_line.strip()
            if not line:
                continue

            total_requests += 1
            unique_ips.add(line.split(maxsplit=1)[0])

            match = REQUEST_RE.search(line)
            if match:
                path = match.group(1)
                path_counts[path] += 1
                first_seen.setdefault(path, line_number)

    if not path_counts:
        raise ValueError("No valid HTTP request paths were found in /app/access.log")

    top_path = min(
        path_counts,
        key=lambda path: (-path_counts[path], first_seen[path]),
    )

    report = {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }

    with REPORT_PATH.open("w", encoding="utf-8") as report_file:
        json.dump(report, report_file, sort_keys=True)
        report_file.write("\n")


if __name__ == "__main__":
    main()
