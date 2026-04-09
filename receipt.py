
item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"  # 7.5% sales tax


print("=" * 40)
print ("             STORE RECEIPT")
print("=" * 40)

price1 = float(item1_price)
price2= float(item2_price)
price3 = float(item3_price)
qty1 = int(item1_qty)
qty2 = int(item2_qty)
qty3 = int(item3_qty)
subtotal1 = price1 * qty1
subtotal2 = price2 * qty2
subtotal3 = price3 * qty3
tax = float(tax_rate)

 

# math time

print(f"{item1_name} {"       "} ${price1} * {qty1} {"      "} ${subtotal1}")
print(f"{item2_name} {"       "} ${price2:.2f} * {qty2} {"      "} ${subtotal2:.2f}")
print(f"{item3_name} {"       "} ${price3} * {qty3} {"    "} ${subtotal3}")

print("-" * 40)


print(f"Subtotal:                        ${subtotal1 + subtotal2 + subtotal3}")
print(f"Tax   ({(tax *100)}%):                     ${((subtotal1 + subtotal2 + subtotal3) * tax):.2f}")

print("=" * 40)

print(f"Grand Total:                     ${((subtotal1 + subtotal2 + subtotal3) + ((subtotal1 + subtotal2 + subtotal3) * tax)):.2f}")

print("=" * 40)