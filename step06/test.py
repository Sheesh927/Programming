# Lists - a data structure in Python

snacks = ['chips', 'pretzels', 'popcorn']
scores = [88, 92, 75, 100]

print(snacks)
print(scores)


print(snacks[0])
print(snacks[2])
print(snacks[-1])

snacks[1] = 'nachos'
print(snacks)


names = []
names.append('Avery')
names.append('Blake')
names.append('Casey')
names.append('Jacob')

print(names)
print(f'There are {len(names)} names.')




prices = [2.50, 1.25, 3.00]

for price in prices:
    print(f'${price:.2f}')


for i in range(len(snacks)):
    print(f'{i + 1}. {snacks[i]}')




scores = []

how_many = int(input("How many scores? "))
for count in range(how_many):
    score = int(input("Score: "))
    scores.append(score)            

print(scores)




scores = [90, 85, 77, 62, 100]

total = 0
passing = 0
for score in scores:
    total = total + score
    if score >= 70:
        passing = passing + 1

average = total / len(scores)
print(f'Total: {total}')
print(f'Average: {average:.1f}')
print(f'Passing: {passing}')





scores = [90, 85, 77, 62, 100]

highest = scores[0]          
for score in scores:
    if score > highest:       
        highest = score

print(f"Highest: {highest}")




scores = [90, 85, 77, 62, 100]

print(sorted(scores))
print(sorted(scores, reverse=True))
print(scores)  


names = ["Avery", "Blake", "Casey"]
print(", ".join(names))   