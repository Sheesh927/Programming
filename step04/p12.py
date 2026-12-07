name = input("Player name: ")
points = int(input("Points scored: "))

bar = ""
for _ in range(points):
    bar += "*"

print(f"{name}: {bar}")