# models/Violation.py
class Violation:
    def __init__(self, plate, state, issue_date, violation_code):
        self.plate = plate
        self.state = state
        self.issue_date = issue_date
        self.violation_code = violation_code

    def __str__(self):
        return f"{self.plate} | {self.state} | {self.issue_date} | {self.violation_code}"