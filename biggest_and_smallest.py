
def find_biggest_and_smallest():
    lists = []
    smallest_num = None
    biggest_num = None
    total = 0
    count = 0
    num_list = int(input("What is the number you want to add in list ? : "))
    # user input number
    for i in range(num_list):
        num = int(input(f"Enter # {i + 1} : "))
        lists.append(num)
    for num in lists:
        if smallest_num is None or smallest_num > num:
            smallest_num = num
        if biggest_num is None or biggest_num < num:
            biggest_num = num
        total += num
        count += 1

    average = total / count
    print(f"The biggest number is : {biggest_num}")
    print(f"The smallest number is : {smallest_num}")
    print(f"Total is : {total}")
    print(f"Count is : {count}")
    print(f"Average is : {average}")

find_biggest_and_smallest()