file_name = open("helloworld.txt")
count = 0
for line in file_name:
    count += 1
print(f"Line count : {count}")
file_name.close();

file_name = open("helloworld.txt")
content = file_name.read()
print(f"Content : {content}")
print(f"Character count : {len(content)}")
file_name.close()