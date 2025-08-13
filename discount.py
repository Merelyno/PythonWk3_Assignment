def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = (discount_percent / 100) * price
        new_price = price - discount
    else:
        return price
    
price = int(input("Enter the price: "))
discount_percent = int(input("Enter the discount percentage: "))

    
new_price = calculate_discount(price, discount_percent)

if new_price == price:
    print("Price is:", new_price)
else:
    print("The new price is:", new_price)
