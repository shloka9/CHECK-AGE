age = int(input("Enter your age to join the UCL fan club: "))

if age >= 10:
    if age <= 20:
        print("You are eligible for the UCL youth fan club!")
    else:
        print("You are older than the youth fan club age limit.")
else:
    print("You are too young to join the UCL youth fan club.")