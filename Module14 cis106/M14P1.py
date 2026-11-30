# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 11:34:45 2026

@author: shama
"""

class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f"{first.lower()}.{last.lower()}@company.com"

    def fullname(self):
        return f"{self.first} {self.last}"

    def compute_bonus(self, rate):
        return rate * self.pay


# Create an Employee object and test basic attributes/methods
emp1 = Employee("Corey", "Schafer", 50000)

print(f"Employee: {emp1.fullname()}")
print(f"Email:    {emp1.email}")
print(f"Salary:   ${emp1.pay:,.2f}")

# Enter a bonus rate and display the computed bonus
bonus_rate = float(input("\nEnter bonus rate (e.g., 0.10 for 10%): "))
bonus = emp1.compute_bonus(bonus_rate)
print(f"Bonus:    ${bonus:,.2f}")