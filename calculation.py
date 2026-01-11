num = int(input("Enter the number you want to calculate:"))
num2 = int(input("Enter your exponent:"))
sum = 1
for i in range(num2):
    sum = sum * num
    print("The answer is:",sum)