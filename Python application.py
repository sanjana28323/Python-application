purchase_amount = float(input("Enter purchase amount: "))

if purchase_amount < 2000:
    discount_rate = 0.05
elif purchase_amount <= 5000:
    discount_rate = 0.10
else:
    discount_rate = 0.15

discount_amount = purchase_amount * discount_rate
amount_after_discount = purchase_amount - discount_amount

gst_amount = amount_after_discount * 0.05
final_amount = amount_after_discount + gst_amount

print("\n--- Bill Summary ---")
print(f"Original Amount       : Rs. {purchase_amount:.2f}")
print(f"Discount ({discount_rate*100:.0f}%)       : Rs. {discount_amount:.2f}")
print(f"Amount After Discount : Rs. {amount_after_discount:.2f}")
print(f"GST (5%)              : Rs. {gst_amount:.2f}")
print(f"Final Payable Amount  : Rs. {final_amount:.2f}")