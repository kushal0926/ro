def load_inventory(filename="inventory.txt"):
    medicines = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue

            parts = line.split(",")

            medicine = {
                "name": parts[0].strip(),
                "brand": parts[1].strip(),
                "stock": int(parts[2].strip()),
                "rate_tablet": float(parts[3].strip()),
                "rate_strip": float(parts[4].strip()),
                "tablets_per_strip": int(parts[5].strip()),
            }

            medicines.append(medicine)

    return medicines


def save_inventory(medicines, filename="inventory.txt"):
    with open(filename, "w") as file:
        for medicine in medicines:
            line = (
                f"{medicine['name']},"
                f"{medicine['brand']},"
                f"{medicine['stock']},"
                f"{medicine['rate_tablet']},"
                f"{medicine['rate_strip']},"
                f"{medicine['tablets_per_strip']}\n"
            )
            file.write(line)


def display_inventory(medicines):
    print("\n" + "=" * 60)
    print(f"{'#':<4} {'Medicine':<25} {'Brand':<20} {'Stock':>8} {'Per Tablet':>10} {'Per Strip':>9}")
    print("=" * 60)

    for i, medicine in enumerate(medicines):
        print(
            f"{i+1:<4} "
            f"{medicine['name']:<25} "
            f"{medicine['brand']:<20} "
            f"{medicine['stock']:>8} "
            f"{medicine['rate_tablet']:>10.2f} "
            f"{medicine['rate_strip']:>9.2f}"
        )

    print("=" * 60)