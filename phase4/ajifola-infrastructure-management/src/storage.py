
import shutil
import json
from pathlib import Path
from datetime import datetime


class ServerStorage:
    def __init__(self):
        self.data_file = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "servers.json"
        )

    def save(self, servers):
        self.data_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with self.data_file.open("w", encoding="utf-8") as file:
            json.dump(servers, file, indent=4)

    def load(self):
        if not self.data_file.exists():
            return []

        try:
            with self.data_file.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Server data must be a JSON list.")

            return data

        except json.JSONDecodeError:
            raise ValueError(
                "Server data file contains invalid JSON."
            )

    def create_backup(self):
        if not self.data_file.exists():
            raise FileNotFoundError("Server data file does not exist.")

        backup_dir = self.data_file.parent.parent / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = backup_dir / f"servers_backup_{timestamp}.json"

        shutil.copy2(self.data_file, backup_file)

        return f"Backup created successfully: {backup_file}"
