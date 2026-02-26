# variables
rank = "No Rank"
scholarship = "No Scholarship defined"

# awaits user input
grade1 = float(input("Enter Grade 1: "))
grade2 = float(input("Enter Grade 2: "))
grade3 = float(input("Enter Grade 3: "))
monthlyIncome = float(input("Enter Monthly Family Income: "))
isGoodConduct = input("Does this student have good conduct (yes/no): ")

# grade computation
finalAvg = (grade1 + grade2 + grade3) / 3 

# evaluation for good conduct
if isGoodConduct.lower() == "yes":
    finalAvg += 0.5
else:
    pass


# evaluation for income
def incomeEval(monthlyIncome):
    if monthlyIncome <= 20000:
      scholarship = "Full Scholarship Granted"
    elif 20000 <= monthlyIncome <= 40000: 
       scholarship = "Partial Scholarship Granted"
    elif monthlyIncome > 40000:
        scholarship = "No Scholarship (Regular Rate)"
    else:
       scholarship = "No Scholarship (Regular Rate)"
    return scholarship
# evaluation for rank
if 95 <= finalAvg <= 100:
    rank = "With Highest Honors"
    scholarship = incomeEval(monthlyIncome)
elif 90 <= finalAvg <= 94:
    rank = "With High Honors"
    scholarship = incomeEval(monthlyIncome)
elif 75 <= finalAvg <= 89:
    rank = "Passed"
    scholarship = incomeEval(monthlyIncome)
elif finalAvg < 75:
    rank = "Failed"
else:
    rank = "Failed" 

if rank == "Failed":
    scholarship = "No Scholarship (Regular Rate)"
else:
    pass


# print results:
print("-- Processing Results -- ")
print(f"Average: {finalAvg}")
print(f"Rank: {rank}")
print(f"Scholarship: {scholarship}")



