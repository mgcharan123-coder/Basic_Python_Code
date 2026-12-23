def is_perfect(number):
    divisor_sum = sum(i for i in range(1, number) if number % i == 0)
    return divisor_sum == number


number = int(input("Enter a number: "))
if is_perfect(number):
    print(f"{number} is a perfect number.")
else:
    print(f"{number} is not a perfect number.")
