# 1. Assignment Operators (=, -=): Store and update values
item_price = 500
quantity = 3
discount = 200





# 2. Arithmetic Operators (*, -, +): Perform math calculations
subtotal = item_price * quantity        # 1500
shipping = 150
final_total = subtotal - discount + shipping  # 1450

# 3. Comparison Operators (>=, ==): Compare values (always returns True or False)
free_shipping_eligible = subtotal >= 1000     # True
check_amount = final_total == 1000       # False

# 4. Logical Operators (and, or, not): Combine conditions
is_member = True
gets_bonus_gift = free_shipping_eligible and is_member  # True

print("Subtotal:", subtotal)
print("Final Total:", final_total)
print("Free Shipping?", free_shipping_eligible)
print("Bonus Gift?", gets_bonus_gift)