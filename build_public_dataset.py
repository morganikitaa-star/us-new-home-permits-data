"""Build a safe, public weekly summary dataset from https://getpermitday.com/teaser.json.

Contains NO builder phone numbers and NO builder names — only city-level counts,
weekly trends, phone coverage percentages, and sample newly permitted metrics.
Full data with builder names & direct phones: https://getpermitday.com/
"""
import csv
import json
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "data"
TEASER_URL = "https://getpermitday.com/teaser.json"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(
        TEASER_URL,
        headers={"User-Agent": "GetPermitDay-PublicDataset/1.0 (+https://getpermitday.com)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    # 1. City-level summary CSV
    summary_path = OUT / "cities_summary.csv"
    with open(summary_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "city_key", "city_name", "updated",
            "homes_last_30_days", "unique_builders_30_days",
            "builder_phone_coverage_pct", "source_url"
        ])
        for key, info in sorted(data.items()):
            if not isinstance(info, dict):
                continue
            w.writerow([
                key,
                info.get("name", ""),
                info.get("updated", ""),
                info.get("homes30", ""),
                info.get("builders30", ""),
                info.get("phonePct", ""),
                f"https://getpermitday.com/home-builders-list/{key}/",
            ])

    # 2. Weekly permit counts CSV
    weekly_path = OUT / "weekly_counts.csv"
    with open(weekly_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["city_key", "city_name", "week_start", "new_home_permits"])
        for key, info in sorted(data.items()):
            if not isinstance(info, dict):
                continue
            for pair in info.get("weeks") or []:
                if isinstance(pair, (list, tuple)) and len(pair) == 2:
                    w.writerow([key, info.get("name", ""), pair[0], pair[1]])

    print(f"Built {summary_path} and {weekly_path} for {len(data)} metros.")


if __name__ == "__main__":
    main()
