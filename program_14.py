String = input("Enter a string: ")
reverse = " "
for i in range(len(String) - 1, -1, -1):
    reverse += String[i]
print("The reverse of the string is: " + reverse)
