file_name = input("Enter file name : ")
open_file = open(file_name)
text = open_file.read()
print(text)

words = text.split()
print(words)
counts = {}
for i in words:
    counts[i]