age = int(input("Age: "))
permit = input("Have a permit? (y/n): ").lower()

if age >= 15 and permit == "y":
    print("You can drive with an adult.")
else:
    print("Not yet.")