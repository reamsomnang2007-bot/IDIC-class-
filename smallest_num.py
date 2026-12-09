# find smallest and biggest number from the list

# biggest_num = None
# smallest_num = None

# for num in lists:
#     if lists is None or smallest_num > num:
#         smallest_num = num
#     if lists in None or biggest_num < num:
#         biggest_num = num


lists = [2, 5, 8, 9, 7, 10, 1, 56, 23, 90]
total = 0
count = 0
smallest_num = lists[0]
biggest_num = lists[0]
for num in lists:
    if smallest_num > num:
        smallest_num = num
    if biggest_num < num:
        biggest_num = num
    total += num
    count += 1

avg = total / count
print(f"The biggest number is {biggest_num}")
print(f"The smallest number is {smallest_num}")
print(f"Total is {total}")
print(f"Count is {count}")
print(f"Average : {avg}")


