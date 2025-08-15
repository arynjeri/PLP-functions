# The function calculates the final price of an item after applying a discount
def calculate_discount(price,discount_percent):  

    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    
    else:
        return price
    
price = float(input("Enter the price of the item:"))
discount_percent = float(input("Enter the discount percentage:"))

#Calling the function to calculate the final price
calculate_discount(price, discount_percent)

final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print(f"The final price after discount is:", (final_price))
else:
    print(f"No discount applied. The price remains: {price}")