def is_armstrong(number):
    digits = str(number)
    n = len(digits)
    total = sum(int(digit) ** n for digit in digits)
    return total == number


number = int(input("Enter a number: "))
if is_armstrong(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")
