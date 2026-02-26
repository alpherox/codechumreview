UserNum = int(input("Enter an integer: "))

# divisibility checker
divisible2 = UserNum / 2 
divisible3 = UserNum / 3
divisible4 = UserNum / 4

#tuples for checker

# for debugging
print("\n[DEBUG]")
print(f"Modulus #1:{divisible2}, #2:{divisible3} #3:{divisible4}")
print("\n[OUTPUT]")

if divisible4 % 1 == 0:
    print("The number is divisible by 4")
elif divisible3 % 1 == 0:
    print("The number is divisible by 3")
elif divisible2 % 1 == 0:
    print("The number is divisible by 2")
else:
    print("The number is not divisible by 2, 3 or 4")
