# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 11:49:15 2026

@author: shama
"""

class Student:
    district_rates = {
        "I": 250.00,
        "O": 500.00,
        "X": 800.00,
        "G": 250.00
    }

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.enrolled_credits = enrolled_credits

    def compute_tuition(self):
        rate = self.district_rates.get(self.district_code.upper(), 500.00)
        return self.enrolled_credits * rate


# Instantiate at least one student of each district code (I, O, X, G)
student1 = Student("Alice", "Johnson", "I", 12)
student2 = Student("Bob", "Smith", "O", 9)
student3 = Student("Carlos", "Gomez", "X", 15)
student4 = Student("Diana", "Lee", "G", 6)

for student in (student1, student2, student3, student4):
    print(f"Student:          {student.first_name} {student.last_name}")
    print(f"District Code:    {student.district_code}")
    print(f"Enrolled Credits: {student.enrolled_credits}")
    print(f"Tuition Owed:     ${student.compute_tuition():,.2f}")
    print("-" * 32)