num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

sumNum = num1 + num2 + num3
isEven = sumNum / 2 % 1
storedNum = (num1, num2, num3)
isDifferent = (-1, -2, -3, -4)
value = any(num in storedNum for num in isDifferent)

print("\n[DEBUGGING MESSAGE]")
print(f"The sum is {sumNum}")
print(f"The modulus value is {isEven}")
print(f"The value is {value}")
print("\n[OUTPUT]")

if sumNum > 0 and num1 != num2 != num3:
    print("All numbers are positive.")
elif  num1 % 1 != 0 and num2 % 1 != 0 and num3 % 1 != 0:
    print("All numbers are negative.")
elif sumNum != 0 and sumNum > -1 and num2 % 1 == 0 and num3 % 1 == 0:
    print("All numbers are even.")
elif isEven == 0.5:
    print("All numbers are odd.")
elif isEven == 0 and sumNum == 0:
    print("The numbers are different.")
else:
    print("The numbers are different.")

