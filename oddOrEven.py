number = int(input("Enter an integer: "))

ifOdd = number % 1
ifEven = number % 2
ifEven2 = number % 3

print(ifOdd, ifEven, ifEven2)

if number % 2 == 1:
    print("Odd number.")
elif number % 2 == 1:
    if number % 3 == 0:
        print("Oddly divisible by 3")
    else:
        print("Even number")
elif ifOdd == 0 and ifEven == 0:
    print("Even number")
elif number % 2 == 0:
    if number % 4 == 0:
        print("Evenly divisible by 4")
    else:
        pass
else:
    pass

