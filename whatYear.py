# get user input
year = int(input("Enter a year: "))

# initilization
isLeapYear100 = year / 100 
isLeapYear400 = year / 400 
isLeapYear4 = year / 4
testModulo = isLeapYear100  == 20 % 1 == 0

# debug 
print(f"the modulus #1 is {isLeapYear100}")
print(f"the modulus #2 is {isLeapYear400}")
print(f"the modulus #3 is {isLeapYear4}")
print(testModulo)

# evaluate
if isLeapYear100 % 1:
    if isLeapYear400 % 1:
        print("It's a leap century year.")
    else:
       print("It's a century year.")
if isLeapYear100 % 1 == 1:
    if LeapYear4 % 1:
        print("It's a leap year.")
else:
    print("It's neither a leap year nor a century year.")


