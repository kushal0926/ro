from inventory import display_inventory, load_inventory
from restock import restock_medicine
from sales import sell_medicine


def print_menu():
    print("\n" + "=" * 40)
    print("       MEDSTORE PVT. LTD.")
    print("=" * 40)
    print("  [1] View Inventory")
    print("  [2] Sell Medicine")
    print("  [3] Restock Medicine")
    print("  [4] Exit")
    print("=" * 40)


def main():
    print("Loading inventory...")
    medicines = load_inventory()
    print(f"Loaded {len(medicines)} medicines.\n")

    while True:
        print_menu()

        choice = input("Enter choice: ").strip()

        if choice == "1":
            display_inventory(medicines)

        elif choice == "2":
            sell_medicine(medicines)

        elif choice == "3":
            restock_medicine(medicines)

        elif choice == "4":
            print("\nExiting MedStore. Goodbye!")
            break

        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
