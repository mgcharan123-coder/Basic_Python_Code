student = {
    "Name": "M.G.CHARAN",
    "Age": 18,
    "Roll.No": "261343",
    "Department": "B.Sc., CS (AI AND ML)",
    "Year": "Ist Year",
    "Tamil": 95,
    "English": 90,
    "Maths": 85,
    "Python": 80
}
print("Student Details: ")
print("-----------------")
for key, value in student.items():
    print(key, ":", value)

total = student["Tamil"] + student["English"] + \
    student["Maths"] + student["Python"]
print("Total Marks: ", total)
print("Average Marks: ", total / 4)

marks = {
    "Tamil": student["Tamil"],
    "English": student["English"],
    "Maths": student["Maths"],
    "Python": student["Python"]
}

highest_subject = max(marks, key=marks.get)
print("Highest Marks in Subject: ", highest_subject,
      "with marks:", marks[highest_subject])

highest_marks = max(marks.values())

print("Highest Marks: ", highest_marks)
print("Highest Marks in Subject: ", highest_subject)
