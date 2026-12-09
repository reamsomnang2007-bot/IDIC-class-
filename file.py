def read_file():
    file_name = input("Enter file name to read : ")
    file_name = f"{file_name}.txt"
    try:
        with open(file_name, "r") as file:
            content = file.read()
        print(content)
    except FileNotFoundError:
        print(f"{file_name} is not found!")

def write_file():
    file_path = input("Enter file name to write : ")
    content = input("Enter your content : ")
    file_path = f"{file_path}.txt"
    content = f"{content}\n"
    with open(file_path, "w") as file:
        file.write(content)

def append_file():
    file_path = input("Enter file name to append : ")
    content = input("Enter your content : ")
    file_path = f"{file_path}.txt"
    content = f"{content}\n"
    with open(file_path, "a") as file:
        file.write(content)

def menu():
    print("----------[ File System ]----------")
    print("[1]. Write File")
    print("[2]. Read File")
    print("[3]. Append File")
    print("[4]. Exit")
    print("-----------------------------------")

while(True):
    menu()
    choice = int(input("Enter your choice : "))
    match(choice):
        case 1:
            print("-----[ Write File ]-----")
            write_file()
            print("------------------------")
        case 2:
            print("-----[ Read File ]-----")
            read_file()
            print("-----------------------")
        case 3:
            print("-----[ Append File ]-----")
            append_file()
            print("-------------------------")
        case 4:
            print("Thank you for your visiting.")
            break
        case _:
            print("Invalid choice. Please enter only 1-4!")