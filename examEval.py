score1 = float(input("Enter the first score: "))
score2 = float(input("Enter the second score: "))

if score1 > score2 and score1 > 80:
    if not score1 > 80:
        print("Good job!")
    else:
        print("Excellent!")
elif not score1 > score2:
    print("Keep up the good work!")
    
