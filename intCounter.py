# variable declaration
positiveCount = 0
negativeCount = 0
zeroCount = 0

int1 = int(input("Enter first integer: "))
int2 = int(input("Enter second integer: "))
int3 = int(input("Enter third integer: "))
int4 = int(input("Enter fourth integer: "))
int5 = int(input("Enter fifth integer: "))

# evaluation
if int1 > 0:
    positiveCount += 1
elif int1 <= -1:
    negativeCount += 1
elif int1 == 0:
    zeroCount += 1
else:
    pass

if int2 > 0:
    positiveCount += 1
elif int2 <= -1:
    negativeCount += 1
elif int2 == 0:
    zeroCount += 1
else:
    pass

if int3 > 0:
    positiveCount += 1
elif int3 <= -1:
    negativeCount += 1
elif int3 == 0:
    zeroCount += 1
else:
    pass

if int4 > 0:
    positiveCount += 1
elif int4 <= -1:
    negativeCount += 1
elif int4 == 0:
    zeroCount += 1
else:
    pass

if int5 > 0:
    positiveCount += 1
elif int4 <= -1:
    negativeCount += 1
elif int5 == 0:
    zeroCount += 1
else:
    pass


# print result
print(f"Positive Count: {positiveCount}")
print(f"Negative count: {negativeCount}")
print(f"Zero Count: {zeroCount}")
