def calculate_discount(price, discount_percent):
    """
    Function to calculate final price after discount.
    Applies discount only if discount_percent is 20% or more.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Main program
# Prompt user for inputs
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)

    print(f"\nFinal Price: {final_price:.2f}")
except ValueError:
    print("Invalid input! Please enter numbers only.")
