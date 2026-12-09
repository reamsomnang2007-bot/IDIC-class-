# word = input("Enter a word : ")
# find = input("Enter a letter to find : ")
# count = 0
# for letter in word:
#     if letter == find:
#         count += 1
# print(f"Count of ' {find} ' in the word : {count}")

# string = "banana"
# print(string[:])

string1 = "Hello"
string2 = "World!"
print(f"{string1} {string2}")

content = "Welcome to Python course"
word = "come"
start = content.find(word)
stop = start + len(word) - 1
if word in content:
    print(f"'{word}' is found in '{content}'.")
print(f"Start index of '{word}' is {start}")
print(f"Stop index of '{word}' is {stop}")
