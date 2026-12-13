import csv
import json
from pathlib import Path
from datetime import datetime


def flatten_value(value):
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    if value is None:
        return ""
    return value


def export_csv(investigation, folder="reports"):
    if not isinstance(investigation, dict):
        raise TypeError("Investigation must be a dictionary.")

    analyses = investigation.get("analyses", [])

    if not analyses:
        raise ValueError("No investigation data available to export.")

    output_folder = Path(folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = output_folder / f"investigation_{timestamp}.csv"

    fieldnames = sorted({
        key
        for analysis in analyses
        if isinstance(analysis, dict)
        for key in analysis
    })

    with filepath.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )

        writer.writeheader()

        for analysis in analyses:
            if isinstance(analysis, dict):
                row = {
                    key: flatten_value(value)
                    for key, value in analysis.items()
                }
                writer.writerow(row)

    return filepath
