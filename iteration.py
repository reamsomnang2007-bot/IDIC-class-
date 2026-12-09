print("Give me any words and I'll show you until you say the word 'stop'")

while True:
    text = input("Enter your words : ")
    if text == "next":
        continue
    if text == "stop":
        print("Good bye!")
        break
    print(text)
print("Finish!")