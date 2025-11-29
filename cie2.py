import sys 
if len(sys.avgv)<5:
    print ("usage:cie2.py item_name quantity price_per_unit discount")
    sys.exit(1)
    
    item_name = sys.avgv[1]
    quantity = int(sys.avgv[2])
    price_per_unit= float(sys.avgv[3])
    discount = float(sys.avgv[4])
else:
    item_name:item
    quantity:2
    price_per_unit = 300
    discount = 20

    total = quantity * price_per_unit
    discount_amount= total * (discount/100)
    final_amount = total- discount_amount
print("item:",item_name)
print("total:",total)
print("discount:",discount_amount)
print("final amount:",final_amount)

