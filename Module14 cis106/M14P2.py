# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 11:35:56 2026

@author: shama
"""

class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.enrolled_credits = enrolled_credits

    def compute_tuition(self):
        if self.district_code.upper() == "I":
            return self.enrolled_credits * 250.00
        else:
            return self.enrolled_credits * 500.00


# Test the class by instantiating objects and adding data
student1 = Student("Alice", "Johnson", "I", 12)
student2 = Student("Bob", "Smith", "O", 9)

for student in (student1, student2):
    print(f"Student:          {student.first_name} {student.last_name}")
    print(f"District Code:    {student.district_code}")
    print(f"Enrolled Credits: {student.enrolled_credits}")
    print(f"Tuition Owed:     ${student.compute_tuition():,.2f}")
    print("-" * 32)