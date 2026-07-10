employees = [
    {"name": "Олена","department": "Marketing","salary":25000},
    {"name": "Ігор","department": "IT","salary": 55000},
    {"name": "Наталія","department": "Marketing","salary":28000},
    {"name": "Олег","department": "HR","salary": 22000},
    {"name": "Андрій","department": "IT","salary": 48000},
    {"name": "Марія","department": "IT","salary": 52000},
]
salary_it = []
count_it = 0
for employee in employees:
    if employee["department"]=="IT":
        salary_it+=employee["salary"]
        count_it+=1
print(f"")


