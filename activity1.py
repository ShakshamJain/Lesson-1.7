medical = input("Do you have a medical cause? ").lower()

if medical == "yes":
    medical = "Y"
else:
    medical = "N"

if medical == "Y":
    print("You can take the exam.")
else:
    attendance = int(input("What is your attendance percentage? "))
    if attendance >= 75:
        print("You can take the exam.")
    else:
        print("You cannot take the exam.")