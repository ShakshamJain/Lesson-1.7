age = int(input("Please Enter Your Age: "))

if age < 18:
    print("You are not eligible to vote.")
else:
    print("You are eligible to vote.")
    if age >= 60:
        print("You are eligible for a senior citizen id.")
    else:
        print("You are not eligible for a senior citizen id.")