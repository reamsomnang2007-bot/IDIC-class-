# file = open("helloworld.txt", "w")

# file.write("Hello, World!")
# file.write("\nI am learning python.")
# file.write("\nWelcome to Cambodia!")
# file.close()
def menu():
    print("-----[ Read and Write File ]-----")
    print("[1]. Write file")
    print("[2]. Read file")
    print("[3]. Exit")
    print("---------------------------------")

def write_file():
    print("-----[ Write File ]-----")
    file_name = input("Enter your file name to write : ")
    file_name = f"{file_name}.txt"
    file = open(file_name, "w")
    content = input("Enter your text : ")
    content = f"{content}\n"
    file.write(content)
    print("------------------------")

def read_file():
    print("-----[ Read File ]-----")
    file_name = input("Enter file name to read : ")
    file_name = f"{file_name}.txt"
    with open(file_name, "r") as file:
        content = file.read()
    print(content)
    print("-----------------------")
def main():
    while(True):
        menu()
        choice = int(input("Enter your choice : "))
        match(choice):
            case 1:
                write_file()
            case 2:
                read_file()
            case 3:
                print("exit program!")
                break
            case _:
                print("Invalid choice!")

main()
        
