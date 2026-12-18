print("----------[ Shorter Code ]----------")
file = open("words.txt", 'r')
content = file.read()
words = content.split()
print(content)
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1
sorted_list = sorted([(v, k) for v, k in count.items()], reverse = True)
print(sorted_list[0:10])
for k, v in sorted_list[:10]:
    print(v, " -> ", k)

print("----------[ Longer Code ]----------")
file_name = open("words.txt", 'r')
count2 = {}
for line in file_name:
    line = line.rstrip("\n")
    words = line.split()
    for word in words:
        count2[word] = count2.get(word, 0) + 1
tem = []
for k, v in count2.items():
    tem.append((v, k))
sorted_list2 = sorted(tem, reverse = True)
print(sorted_list2[:10])
for k, v in sorted_list2[:10]:
    print(v, " -> ", k)
