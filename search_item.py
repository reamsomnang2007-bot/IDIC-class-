lists = [2, 3, 4, 5, 6, 1, 9, 10]

def search_item(lists, target):
    for i in range(len(lists)):
        if lists[i] == target:
            return i
    return None
def find_index(index):
    if index == None:
        print("Not found!")
    else:
        print(f"The number not found at index : {index}")

index = search_item(lists, 10)
find_index(index)