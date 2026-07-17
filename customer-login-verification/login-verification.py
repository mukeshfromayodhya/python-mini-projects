# Customer details input
customer_name = input("Enter customer name: ")
purchase_amount = float(input("Enter purchase amount: "))
premium = input("Are you a premium member? (yes/no): ").strip().lower()

# Discount
discount = 0
if purchase_amount < 2000:
    discount = 0
elif purchase_amount < 5000:
    discount = 10
else:
    discount = 20
# Additional discount for premium members
if premium == "yes":
    discount += 5

# Calculation
discount_amount = purchase_amount * discount / 100
final_bill = purchase_amount - discount_amount

# Display bill
print("\n========== BILL ==========")
print(f"Customer Name      : {customer_name}")
print(f"Original Bill      : ₹{purchase_amount:.2f}")
print(f"Discount           : {discount}%")
print(f"Discount Amount    : ₹{discount_amount:.2f}")
print(f"Final Payable Bill : ₹{final_bill:.2f}")

# Bonus
if final_bill > 10000:
    print("Eligible for Free Shipping!")
else:
    print("Not Eligible for Free Shipping.")

print("==========================")