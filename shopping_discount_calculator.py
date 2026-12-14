
def calculate_discount(price):
    return price * 0.10


def calculate_final_price(price):
    discount = calculate_discount(price)
    return price - discount


# Track total savings
total_savings = 0

while True:

    # Validate item price
    while True:
        try:
            price = float(input("Enter item price: "))

            if price <= 0:
                print("Invalid price. Please enter an amount greater than zero.")
            else:
                break

        except ValueError:
            print("Invalid input. Please enter numbers only.")

    # Calculate discount and final price
    discount = calculate_discount(price)
    final_price = calculate_final_price(price)

    # Add discount to total savings
    total_savings += discount

    # Display purchase receipt
    print("\n===== PURCHASE RECEIPT =====")
    print("Original price:", price)
    print("Discount:", discount)
    print("Final price:", final_price)
    print("============================")

    # Validate user's response
    while True:
        choice = input(
            "Do you want to calculate another purchase? (yes/no): "
        ).lower()

        if choice == "yes" or choice == "no":
            break
        else:
            print("Invalid response. Please enter yes or no.")

    # End shopping
    if choice == "no":
        print("\n===== SHOPPING SUMMARY =====")
        print("Total savings:", total_savings)
        print("Thank you for shopping with Ajifola!")
        break
