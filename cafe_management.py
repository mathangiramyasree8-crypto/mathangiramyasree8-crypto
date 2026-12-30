"""Ramya's Cafe: command-line ordering and billing."""

MENU = {"Coffee": 120, "Tea": 100, "Latte": 140, "Cappuccino": 160, "Espresso": 170}
SIZES = {"Small": 240, "Medium": 320, "Large": 360}
ADD_ONS = {"Biscuit": 20, "Cookies": 30}
GST = 5  # flat charge, as in the original program
DISCOUNT_ABOVE = 700
DISCOUNT_RATE = 0.15


def calculate_bill(item, size, add_on, quantity):
    """Return (subtotal, discount, amount_payable)."""
    subtotal = (MENU[item] + SIZES[size] + ADD_ONS[add_on]) * quantity
    total = subtotal + GST
    discount = total * DISCOUNT_RATE if total > DISCOUNT_ABOVE else 0
    return subtotal, discount, total - discount


def ask_choice(label, options):
    """Keep asking until the user types one of the options."""
    while True:
        value = input(f"Enter {label} ({', '.join(options)}): ").strip().title()
        if value in options:
            return value
        print("Sorry, that is not available.")


def ask_quantity():
    while True:
        value = input("Enter the quantity: ").strip()
        if value.isdecimal() and int(value) > 0:
            return int(value)
        print("Please enter a whole number above 0.")


def main():
    print("WELCOME TO RAMYA'S CAFE")
    item = ask_choice("your order", MENU)
    size = ask_choice("the size", SIZES)
    add_on = ask_choice("the add-on", ADD_ONS)
    quantity = ask_quantity()
    subtotal, discount, payable = calculate_bill(item, size, add_on, quantity)

    print("\n--------- CAFE BILL ---------")
    print(f"Item           : {item}")
    print(f"Size           : {size}")
    print(f"Add-on         : {add_on}")
    print(f"Quantity       : {quantity}")
    print(f"Subtotal       : ₹{subtotal}")
    print(f"GST            : ₹{GST}")
    print(f"Discount       : ₹{discount:.2f}")
    print(f"Amount Payable : ₹{payable:.2f}")
    print("-----------------------------")


if __name__ == "__main__":
    main()
