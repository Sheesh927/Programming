def average_of_three(a, b, c):

    return (a + b + c) / 3

s1 = float(input("Score 1: "))
s2 = float(input("Score 2: "))
s3 = float(input("Score 3: "))

avg = average_of_three(s1, s2, s3)
print(f"Average: {avg:.1f}")