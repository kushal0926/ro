from inventory import save_inventory, display_inventory
from invoices import generate_sales_invoice


def get_unit_choice():
    while True:
        unit = input("Buy by (tablet/strip): ").strip().lower()
        if unit in ("tablet", "strip"):
            return unit
        print("Invalid. Enter 'tablet' or 'strip'.")


def get_quantity(unit, medicine):
    while True:
        try:
            qty = int(input(f"Quantity ({unit}s): ").strip())
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue

            # convert to tablets to check stock
            if unit == "strip":
                tablets_needed = qty * medicine["tablets_per_strip"]
            else:
                tablets_needed = qty

            if tablets_needed > medicine["stock"]:
                available = medicine["stock"]
                if unit == "strip":
                    available = medicine["stock"] // medicine["tablets_per_strip"]
                print(f"Not enough stock. Available: {available} {unit}(s).")
                continue

            return qty, tablets_needed

        except ValueError:
            print("Invalid input. Enter a number.")


def calculate_subtotal(unit, qty, medicine):
    if unit == "tablet":
        rate = medicine["rate_tablet"]
        subtotal = qty * rate
        discount = 0.0
    else:
        rate = medicine["rate_strip"]
        if qty >= 2:
            discount = qty * rate * 0.05
        else:
            discount = 0.0
        subtotal = (qty * rate) - discount

    return rate, discount, subtotal


def sell_medicine(medicines):
    customer_name = input("\nEnter customer name: ").strip()
    if customer_name == "":
        print("Customer name cannot be empty.")
        return

    cart = []

    while True:
        display_inventory(medicines)

        # pick medicine
        while True:
            try:
                choice = int(input("\nEnter medicine number: ").strip())
                if 1 <= choice <= len(medicines):
                    break
                print(f"Enter a number between 1 and {len(medicines)}.")
            except ValueError:
                print("Invalid input. Enter a number.")

        medicine = medicines[choice - 1]
        print(f"\nSelected: {medicine['name']} ({medicine['brand']})")

        unit = get_unit_choice()
        qty, tablets_needed = get_quantity(unit, medicine)
        rate, discount, subtotal = calculate_subtotal(unit, qty, medicine)

        # deduct from stock
        medicine["stock"] -= tablets_needed

        cart.append({
            "name": medicine["name"],
            "unit": unit,
            "qty": qty,
            "rate": rate,
            "discount": discount,
            "subtotal": subtotal,
        })

        print(f"Added to cart. Subtotal: Rs. {subtotal:.2f}")

        another = input("\nAdd another medicine? (yes/no): ").strip().lower()
        if another != "yes":
            break

    if len(cart) == 0:
        print("Cart is empty. No invoice generated.")
        return

    generate_sales_invoice(customer_name, cart)
    save_inventory(medicines)
    print("Stock updated.")