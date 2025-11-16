import json
import os
from typing import List, Optional
from models import Applicant

class Storage:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _read_all(self) -> List[dict]:
        with open(self.filepath, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def _write_all(self, data: List[dict]):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def add_applicant(self, applicant: Applicant):
        data = self._read_all()
        data.append(applicant.to_dict())
        self._write_all(data)

    def get_all_applicants(self) -> List[Applicant]:
        data = self._read_all()
        return [Applicant.from_dict(item) for item in data]

    def find_by_email(self, email: str) -> Optional[Applicant]:
        data = self._read_all()
        for item in data:
            if item.get("email") == email:
                return Applicant.from_dict(item)
        return None
