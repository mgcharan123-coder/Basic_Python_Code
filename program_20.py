text = input("Enter a String: ")
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print("Character Frequency:")
for char, count in frequency.items():
    print(char, ":", count)
