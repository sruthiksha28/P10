number = int(input("Enter the number: "))
power = int(input("Enter the power of the number: "))

result = 1

for i in range(power):
    result *= number

print("the result of the power is", result)