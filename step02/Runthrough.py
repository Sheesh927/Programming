player = 'Harden'
avg_points = 18

print(f'{player} scored and average of {avg_points} points.')
print(avg_points)


name = input('what is your name?: ')
print(f'Hi, {name}')

quanity = int(input('How many? '))
price = float(input('Price each: '))
print(f'Total: ${quanity * price}')

slices = 47

whole_14_pizza = slices // 8
extra_slices = slices % 8
print(f'we need {whole_14_pizza} pizzas')
print(f'we have {extra_slices} extra slices')

total = 7.5
print(f'Total: ${total:.2f}')

TICKET_PRICE = 8.5
TAX_RATE = 0.07

tickets = int(input('Tickets: '))
subtotal = TICKET_PRICE * tickets
tax = TAX_RATE * subtotal
print(f'Subtotal: ${subtotal:.2f}')
print(f'Tax: ${tax:.2f}')
print(f'Total: ${subtotal + tax:.2f}')
