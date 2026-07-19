import json
import re
from collections import Counter
from pathlib import Path


def expected():
    paths = Counter()
    ips = set()
    total = 0

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(
                r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ',
                line,
            )

            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists():
    assert Path("/app/report.json").exists()


def test_report_contents():
    data = json.load(open("/app/report.json"))
    assert data == expected()