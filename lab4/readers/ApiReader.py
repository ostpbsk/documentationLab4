# readers/ApiReader.py
import requests
from models.Violation import Violation

class ApiReader:
    def read(self):
        url = "https://data.cityofnewyork.us/resource/nc67-uf89.json?$limit=20"

        response = requests.get(url)
        raw_data = response.json()

        data = []
        for row in raw_data:
            v = Violation(
                row.get("plate"),
                row.get("state"),
                row.get("issue_date"),
                row.get("violation_code")
            )
            data.append(v)

        return data