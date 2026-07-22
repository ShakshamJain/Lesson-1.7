print("What kind of ride would you like to go one?")
print("1. Bike")
print("2. Car")

choice1 = int(input("Enter your choice: "))

if choice1 == 1:
    print("Choose what kind of bike you would like to ride.")
    print("1. Dirt Bike")
    print("2. Sports Bike")
    choice2 = int(input("Enter your choice: "))
    if choice2 == 1:
        print("You have chosen the dirt bike.")
    else:
        print("You have chosen the sports bike.")
elif choice1 == 2:
    print("Choose what kind of car youu would like to ride.")
    print("1. BMW")
    print("2. Mercedes")
    choice3 = int(input("Enter your choice: "))
    if choice3 == 1:
        print("You have chosen the BMW.")
    else:
        print("You have chosen the Mercedes.")
else:
    print("Wrong Choice.")