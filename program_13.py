String = input("Enter a string: ")
reverse = String[::-1]
if String == reverse:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
