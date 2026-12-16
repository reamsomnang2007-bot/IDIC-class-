# students = {
#     "id" : 108516,
#     "name" : "Ream Somnang",
#     "gender" : "Male",
#     "age" : 19,
#     "Major" : "Information Technology Engineering"
# }

# for key, value in students.items():
#     print(f"{key} : {value}")

# student = {1 : "Vith", 2 : "Piseth", 3 : "Kao"}
# print(f"Student : {student}")
# print(f"Get value from key 1 is : {student[1]}")
# copyStudent = student.copy()
# print(f"Copy Student Ranking : {copyStudent}")
# # print(f"Clear : {studentRanking.clear()}")
# print(f"Keys : {student.keys()}")
# print(f"Values : {student.values()}")
# print(f"Items : {student.items()}")
# print(f"Get student 1 : {student.get(1, "not found!")}")


animals = ["cat", "dog", "rat", "cat", "rabbit", "dog", "cat"]

count = dict()
for i in animals:
    if i not in count:
        count[i] = 1
    else:
        count[i] += 1
print(count)


counting = dict()
for i in animals:
    counting[i] = counting.get(i, 0) + 1
print(counting)