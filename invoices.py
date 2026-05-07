from datetime import datetime


def generate_sales_invoice(customer_name, cart):
    now = datetime.now()
    filename = f"invoice_{now.strftime('%Y%m%d_%H%M%S')}.txt"

    grand_total = sum(item["subtotal"] for item in cart)
    total_discount = sum(item["discount"] for item in cart)

    with open(filename, "w") as f:
        f.write("=" * 55 + "\n")
        f.write("         MEDSTORE PVT. LTD. - SALES INVOICE\n")
        f.write("=" * 55 + "\n")
        f.write(f"Invoice No : {filename}\n")
        f.write(f"Date       : {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Customer   : {customer_name}\n")
        f.write("-" * 55 + "\n")
        f.write(f"{'Medicine':<20} {'Unit':<8} {'Qty':>4} {'Rate':>8} {'Disc':>7} {'Total':>8}\n")
        f.write("-" * 55 + "\n")

        for item in cart:
            f.write(
                f"{item['name']:<20} "
                f"{item['unit']:<8} "
                f"{item['qty']:>4} "
                f"{item['rate']:>8.2f} "
                f"{item['discount']:>7.2f} "
                f"{item['subtotal']:>8.2f}\n"
            )

        f.write("-" * 55 + "\n")
        f.write(f"{'Total Discount':<38} {total_discount:>8.2f}\n")
        f.write(f"{'GRAND TOTAL':<38} {grand_total:>8.2f}\n")
        f.write("=" * 55 + "\n")
        f.write("       Thank you for your purchase!\n")
        f.write("=" * 55 + "\n")

    print(f"\nSales invoice saved as: {filename}")
    return filename


def generate_restock_note(supplier_name, restock_items):
    now = datetime.now()
    filename = f"restock_{now.strftime('%Y%m%d_%H%M%S')}.txt"

    grand_total = sum(item["subtotal"] for item in restock_items)

    with open(filename, "w") as f:
        f.write("=" * 55 + "\n")
        f.write("         MEDSTORE PVT. LTD. - RESTOCK NOTE\n")
        f.write("=" * 55 + "\n")
        f.write(f"Note No    : {filename}\n")
        f.write(f"Date       : {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Supplier   : {supplier_name}\n")
        f.write("-" * 55 + "\n")
        f.write(f"{'Medicine':<20} {'Unit':<8} {'Qty':>4} {'Rate':>8} {'Total':>8}\n")
        f.write("-" * 55 + "\n")

        for item in restock_items:
            f.write(
                f"{item['name']:<20} "
                f"{item['unit']:<8} "
                f"{item['qty']:>4} "
                f"{item['rate']:>8.2f} "
                f"{item['subtotal']:>8.2f}\n"
            )

        f.write("-" * 55 + "\n")
        f.write(f"{'GRAND TOTAL':<38} {grand_total:>8.2f}\n")
        f.write("=" * 55 + "\n")
        f.write("       Stock received successfully.\n")
        f.write("=" * 55 + "\n")

    print(f"\nRestock note saved as: {filename}")
    return filename