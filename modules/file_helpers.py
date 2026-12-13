from pathlib import Path
import json
from datetime import datetime

def save_json(data, filename, folder="reports"):
    report_dir = Path(folder)
    report_dir.mkdir(parents=True, exist_ok=True)

    path = report_dir / filename
    path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )
    return path

def load_json(filename, folder="reports"):
    path = Path(folder) / filename

    if not path.exists():
        raise FileNotFoundError(f"Report not found: {filename}")

    return json.loads(path.read_text(encoding="utf-8"))

def create_timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")
