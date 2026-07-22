attendance = int(input("Enter your attendance percentage: "))

if attendance >= 75:
    marks = int(input("Enter your marks: "))
    if marks >= 85:
        print("You are eligible for a full scholarship.")
    elif 85>marks and marks>=70:
        print("You are eligible for a half scholarship.")
    else:
        print("You are not eligibke for any scholarship.")
else:
    print("You are not eligibke for any scholarship.")