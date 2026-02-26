import math

num = int(input("Enter an integer: "))

# debugging
isSquare = num % 2  
squared = math.sqrt(num)
cubed = math.cbrt(num)
if squared % 1 == 0:
    print("Perfect in every way.")
elif cubed % 2 == 0:
    print("Perfect even in cubes.")
elif cubed % 1 == 0 and cubed % 2 != 0:
    print("Perfect in an odd way.")
else:
    print(f"Nothing special")

print(isSquare)
print(squared)
print(cubed)
