import math

birthYear = int(input("Enter your birth year: "))
currentYear = int(input("Enter the current year: "))

currentAge = currentYear - birthYear
squaredAge = currentAge * currentAge
isSquared = math.sqrt(squaredAge)
calculated = isSquared % 2

print(isSquared)
print(squaredAge)

if isSquared != 1 and isSquared == 0 and isSquared > 500:
        print("Your age is not perfect square.") 
elif isSquared == 1:
    print("Your age is a perfect square.")
else:
    print("Your age is not a perfect square.")

