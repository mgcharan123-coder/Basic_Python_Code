def reverse_number(num):
    reverse = 0
    while num > 0:
        digit = num % 10
        reverse = (reverse * 10) + digit
        num //= 10
    return reverse


num = int(input("Enter a number to reverse: "))
result = reverse_number(num)
print(f"Reversed number: {result}")
