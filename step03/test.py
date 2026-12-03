name = input('What is your name? ')
age = int(input('How old are you? '))

next_year = age + 1

print(f'Hi, {name}!')
print(f'Next year you will be {next_year}.')


temp = int(input('Tempature: '))

if temp <= 32: 
    print('Its freezing! Wear a coat.')
elif temp <= 60: 
    print('Its cold, maybe wear a jacket')
elif temp <=80: 
    print('It\'s really nice outside, wear a t shirt')
else:
    print('It\'s warm. Don\'t overdress.')

total = 0

for item in range(1, 4):
    price = float(input(f"Price of item {item}: "))
    total = total + price 

print(f'Total: ${total:.2f}')



rating = int(input('Rate your teacher: (1-5):'))

while rating < 1 or rating > 5:
    print('Please enter a valid rating.')
    rating = int(input('Rate your teacher: (1-5):'))

print(f'Thanks for the {rating}!')
