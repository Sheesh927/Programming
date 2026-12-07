FREE_SHIPPING_MIN = 50.00
SHIPPING_COST = 5.99
GIFT_WRAP_COST = 3.00

total = float(input("Order total: "))
wrap = input("Gift wrap? (y/n): ").lower()

if total < FREE_SHIPPING_MIN:
    total += SHIPPING_COST

if wrap == "y":
    total += GIFT_WRAP_COST

print(f"Final total: ${total:.2f}")