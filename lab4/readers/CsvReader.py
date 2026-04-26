# readers/CsvReader.py
import csv
from models.Violation import Violation

class CsvReader:
    def read(self, file_path):
        data = []
        with open(file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                v = Violation(
                    row.get("Plate"),
                    row.get("State"),
                    row.get("Issue Date"),
                    row.get("Violation Code")
                )
                data.append(v)
        return data