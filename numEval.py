import math 

num = int(input("Enter an integer: "))

squared = math.sqrt(num)
cubed = math.cbrt(num)

if squared % 1 == 0 and cubed % 2 == 0:
    print("Perfect in every way")
elif cubed % 2 == 0:
    print("Print in even cubes")
elif cubed != 0:
    if cubed % 2 != 1:
        print("Nothing special")
    elif cubed % 2 == 0:
        print("Perfect in an odd way")
    else:
        print("Perfect in an odd way")
elif cubed % 2 == 0:
    if cubed % 2 != 0 and squared != 0:
        print("Nothing special")
    else:
        print("Perfect in an odd way")
else:
    print("Nothing special")
