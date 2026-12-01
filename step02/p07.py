TAX_RATE = 0.0675
price = float(input('Enter a price: '))
tax = TAX_RATE * price
total = price + tax


print(f'Price: ${price:.2f} ')
print(f'Tax: ${tax:.2f}')
print(f'Total: ${tax + price:.2f}')