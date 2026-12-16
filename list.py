# def custom_range(start, stop, step = 1):
#     items = []
#     while start < stop:
#         items.append(start)
#         start += step
#     return items

# result = custom_range(1, 10, 3)
# print(result)

students = [["piseth", 19, 'M', 90], ["kosal", 20, "Male", 89], ["dara", 19, "Male", 70]]

for student in students:
    print(f" {students.index(student) + 1} ".center(13, "*"))
    for item in student:
        print(item)