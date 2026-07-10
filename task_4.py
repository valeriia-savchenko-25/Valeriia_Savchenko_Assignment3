employees = [
    {"name": "Олена","department": "Marketing","salary":25000},
    {"name": "Ігор","department": "IT","salary": 55000},
    {"name": "Наталія","department": "Marketing","salary":28000},
    {"name": "Олег","department": "HR","salary": 22000},
    {"name": "Андрій","department": "IT","salary": 48000},
    {"name": "Марія","department": "IT","salary": 52000},
]

def get_department_stats(employees, target_department):
    department_employees = []
    total_salary = 0
    count_employees = 0
    for employee in employees:
        if employee["department"]==target_department:
            department_employees.append(employee)
            total_salary += employee["salary"]
            count_employees += 1
    average_salary = round(total_salary / count_employees,2)
    top_earner_salary = max(department_employees, key=lambda x: x["salary"])
    top_earner_salary["bonus"]=top_earner_salary["salary"]*0.1
    return{"Department": target_department,
           "Average salary": average_salary,
           "Top earner": top_earner_salary["name"],
           "Bonus": top_earner_salary["bonus"],
           "Number of employees": count_employees
           }

print(get_department_stats(employees,"IT"))
print(get_department_stats(employees,"Marketing"))

