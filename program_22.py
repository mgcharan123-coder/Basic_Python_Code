def reverse(n):
    return int(str(n)[::-1])


def is_adam(num):
    return reverse(num ** 2) == reverse(num) ** 2


num = int(input("Enter a number: "))

if is_adam(num):
    print(num, "is an Adam number")
else:
    print(num, "is not an Adam number")
