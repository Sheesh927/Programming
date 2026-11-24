age = 16
print(age >= 16)
print(age <= 16)
print(age == 17)
print(age != 16)

score = int(input('Score: '))

if score >=90: 
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print(f'The score you entered is {score}')
print(f'Your grade is {grade}')


age = int(input("Age: "))

if age < 0 or age > 120:
    print("Error: age must be 0 to 120.")
elif age >= 13 and age <= 19:
    print("You are a teenager.")
else:
    print("You are not a teenager.")


day = input("Day of the week: ")

if day.lower() == "tuesday": 
    print("Half-price day!")
else:
    print("Regular price.")
print(day.lower())


total = 11.00 

day = input("Day: ")
three_d = input("3D? (y/n): ")
popcorn = input('Popcorn? (y/n):')

if popcorn == 'y':
    total = + 2.00
if day.lower() == "tuesday":
    total = total - 3.00           
if three_d.lower() == "y":
    total = total + 2.50            

print(f"Total: ${total:.2f}")
