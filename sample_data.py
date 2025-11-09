#!/usr/bin/env python3
"""
sample_data.py - Generates fake user data in CSV format
"""

import csv
from faker import Faker

fake = Faker()

def generate_users(count=10):
    with open("users.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "email", "city"])
        for i in range(1, count + 1):
            writer.writerow([i, fake.name(), fake.email(), fake.city()])

if __name__ == "__main__":
    generate_users(10)
    print("users.csv created with 10 fake users!")