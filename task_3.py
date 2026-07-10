exam_results = [
    {"student_name": "Анна","score": 91},
    {"student_name": "Богдан","score": 58},
    {"student_name": "Вікторія","score": 75},
    {"student_name": "Григорій","score": 45},
    {"student_name": "Валерія","score": 100},
    {"student_name": "Тетяна","score": 100}
]
passing_score = 60# Прохідний бал
total = 0
students_passed = 0
for student in exam_results:
    if student["score"] >= passing_score:
        student["passed"]=True
        total+=student["score"]
        students_passed+=1
    else:
        student["passed"]=False
average_score = total/students_passed

for student in exam_results:
    if student["score"] > average_score:
        student["grade"]="above average"
    elif student["score"] == average_score:
        student["grade"] = "average"
    else:
        student["grade"] = "below average"
print(exam_results)
print(f"Average score: {average_score}")
