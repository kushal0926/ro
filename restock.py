from inventory import display_inventory, save_inventory
from invoices import generate_restock_note


def get_restock_quantity(unit):
    while True:
        try:
            qty = int(input(f"Quantity ({unit}s): ").strip())
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
            return qty
        except ValueError:
            print("Invalid input. Enter a number.")


def restock_medicine(medicines):
    supplier_name = input("\nEnter supplier name: ").strip()
    if supplier_name == "":
        print("Supplier name cannot be empty.")
        return

    restock_items = []

    while True:
        display_inventory(medicines)

        # pick medicine
        while True:
            try:
                choice = int(input("\nEnter medicine number to restock: ").strip())
                if 1 <= choice <= len(medicines):
                    break
                print(f"Enter a number between 1 and {len(medicines)}.")
            except ValueError:
                print("Invalid input. Enter a number.")

        medicine = medicines[choice - 1]
        print(f"\nSelected: {medicine['name']} ({medicine['brand']})")

        # pick unit
        while True:
            unit = input("Restock by (tablet/strip): ").strip().lower()
            if unit in ("tablet", "strip"):
                break
            print("Invalid. Enter 'tablet' or 'strip'.")

        qty = get_restock_quantity(unit)

        # convert to tablets and add to stock
        if unit == "strip":
            tablets_to_add = qty * medicine["tablets_per_strip"]
            rate = medicine["rate_strip"]
        else:
            tablets_to_add = qty
            rate = medicine["rate_tablet"]

        subtotal = qty * rate
        medicine["stock"] += tablets_to_add

        restock_items.append(
            {
                "name": medicine["name"],
                "unit": unit,
                "qty": qty,
                "rate": rate,
                "subtotal": subtotal,
            }
        )

        print(
            f"Stock updated. Added {tablets_to_add} tablets. New stock: {medicine['stock']}"
        )

        another = input("\nAdd another medicine? (yes/no): ").strip().lower()
        if another != "yes":
            break

    if len(restock_items) == 0:
        print("Nothing restocked. No note generated.")
        return

    generate_restock_note(supplier_name, restock_items)
    save_inventory(medicines)
    print("Inventory saved.")
