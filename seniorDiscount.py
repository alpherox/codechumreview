age = int(input("Enter your age: "))
income = input("Enter your income: ")

incomeValue = float(income.replace('$', ""))

if age >= 60 and incomeValue <= 10000:
    print("Eligible for senior discount")
elif age >= 60 and incomeValue > 10000:
    print("Not eligible for senior citizen discount.")
elif age < 60:
    print("Not eligible for senior citizen discount.")
else:
    print("Not eligible for senior citizen discount.")

