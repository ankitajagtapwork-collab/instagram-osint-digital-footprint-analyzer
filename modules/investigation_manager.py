import json
import re
from pathlib import Path
from datetime import datetime


class InvestigationManager:

    def __init__(self, folder="reports"):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.current = self._new_investigation()

    def _new_investigation(self):
        return {
            "project": "Instagram OSINT & Digital Footprint Analyzer",
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "analyses": []
        }

    def add(self, result):
        if not isinstance(result, dict):
            raise TypeError("Analysis result must be a dictionary.")

        self.current["analyses"].append(result)

    def has_data(self):
        return bool(self.current["analyses"])

    def save(self):
        if not self.has_data():
            raise ValueError("No investigation data available.")

        usernames = [
            item.get("username")
            for item in self.current["analyses"]
            if item.get("username")
        ]

        username = usernames[0] if usernames else "investigation"
        safe_name = re.sub(r"[^A-Za-z0-9_-]", "_", username)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filepath = self.folder / f"{safe_name}_{timestamp}.json"

        report_data = dict(self.current)
        report_data["saved_at"] = datetime.now().isoformat(
            timespec="seconds"
        )

        filepath.write_text(
            json.dumps(report_data, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )

        return filepath

    def list_reports(self):
        return sorted(
            self.folder.glob("*.json"),
            key=lambda file: file.stat().st_mtime,
            reverse=True
        )

    def load(self, filepath):
        filepath = Path(filepath)

        if filepath.parent.resolve() != self.folder.resolve():
            raise ValueError("Invalid report location.")

        if filepath.suffix.lower() != ".json":
            raise ValueError("Invalid report format.")

        if not filepath.is_file():
            raise FileNotFoundError("Investigation report not found.")

        with filepath.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict) or not isinstance(
            data.get("analyses"), list
        ):
            raise ValueError("Invalid investigation report.")

        return data

    def start_new(self):
        self.current = self._new_investigation()
