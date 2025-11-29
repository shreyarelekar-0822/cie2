import sys

if len(sys.argv) < 5:
    print("usage: cie2.py item_name quantity price_per_unit discount")

    item_name = "item"
    quantity = 2
    price_per_unit = 300
    discount = 20
else:

    item_name = sys.argv[1]
    quantity = int(sys.argv[2])
    price_per_unit = float(sys.argv[3])
    discount = float(sys.argv[4])

total = quantity * price_per_unit
discount_amount = total * (discount / 100)
final_amount = total - discount_amount

print("item:", item_name)
print("total:", total)
print("discount:", discount_amount)
print("final amount:", final_amount)