
# SUPERMARKET BILLING SYSTEM
# Introduction to Programming Group Project

print("=" * 60)
print("      WELCOME TO THE SUPERMARKET BILLING SYSTEM")
print("=" * 60)

continue_program = "yes"

while continue_program.lower() == "yes":

    # Lists to store product information
    product_names = []
    quantities = []
    unit_prices = []
    product_totals = []

    subtotal = 0

    print("\nEnter Customer Details")

    number_of_products = int(input("How many products are being purchased? "))

    # Input products
    for i in range(number_of_products):

        print("\nProduct", i + 1)

        name = input("Enter product name: ")

        quantity = int(input("Enter quantity: "))

        price = float(input("Enter unit price: "))

        total = quantity * price

        product_names.append(name)
        quantities.append(quantity)
        unit_prices.append(price)
        product_totals.append(total)

        subtotal += total

    # Discount calculation
    if subtotal > 500:
        discount = subtotal * 0.10
    else:
        discount = 0

    final_amount = subtotal - discount

    # Receipt
    print("\n")
    print("=" * 70)
    print("                 SUPERMARKET RECEIPT")
    print("=" * 70)

    print("{:<20}{:<10}{:<15}{:<15}".format(
        "Product",
        "Qty",
        "Unit Price",
        "Total"
    ))

    print("-" * 70)

    for i in range(number_of_products):
        print("{:<20}{:<10}{:<15.2f}{:<15.2f}".format(
            product_names[i],
            quantities[i],
            unit_prices[i],
            product_totals[i]
        ))

    print("-" * 70)

    print(f"Subtotal      : Le{subtotal:.2f}")
    print(f"Discount      : Le{discount:.2f}")
    print(f"Amount Payable: Le{final_amount:.2f}")

    print("=" * 70)

    # Process another customer
    continue_program = input(
        "\nDo you want to process another customer? (yes/no): "
    )

print("\nThank you for using the Supermarket Billing System!")