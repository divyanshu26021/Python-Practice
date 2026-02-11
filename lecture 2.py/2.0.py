# # Function to check if a number is Armstrong
# def is_armstrong(num):
#     digits = len(str(num))
#     total = sum(int(digit) ** digits for digit in str(num))
#     return total == num

# # Take input from user
# num = int(input("Enter a number: "))

# if is_armstrong(num):
#     print(f"{num} is an Armstrong number.")
# else:
#     print(f"{num} is not an Armstrong number.")


# 4

n = 1634
num = n
total = 0
nod = len(str(n))  # Number of digits

while num > 0:
    id = num % 10  # Get the last digit
    total += id ** nod  # Add the digit raised to the power of number of digits
    num //= 10  # Remove the last digit

# Check if the number is an Armstrong number
if total == n:
    print(f"{n} is an Armstrong number.")
else:
    print(f"{n} is not an Armstrong number.")
















