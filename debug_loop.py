

employees = [
    {"name": "Arun", "city": "Chennai"},
    {"name": "Priya", "city": "Chennai"},
    {"name": "Rahul", "city": "Bangalore"},
    {"name": "Divya", "city": "Chennai"},
]

for employee in employees:
    if employee["city"].lower() == "chennai":
        print(employee["name"])
