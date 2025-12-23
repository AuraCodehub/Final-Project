
from models import Bale
from utils import calculate_break_even, find_bale, stock_report

bales = [] 1


def add_bale():
    bale_id = input("Enter Bale ID: ")
    category = input("Enter Category (e.g. Jeans, Shirts): ")
    grade = input("Enter Grade (First Selection / Grade B): ")
    price = float(input("Enter Purchase Price (GHS): "))

    bale = Bale(bale_id, category, grade, price)
    bales.append(bale)
    print(" Bale added successfully.\n")


def sell_bale():
    bale_id = input("Enter Bale ID to sell: ")
    bale = find_bale(bales, bale_id)

    if bale:
        break_even = calculate_break_even(bale.purchase_price)
        bales.remove(bale)
        print(f" Bale sold.")
        print(f"Break-even Price: GHS {break_even:.2f}\n")
    else:
        print("Bale not found.\n")


def view_stock():
    if not bales:
        print("No bales in stock.\n")
        return

    for bale in bales:
        print(bale)

    print(f"\n Total Stock Remaining: {stock_report(bales)}\n")


def main():
    while True:
        print("KANTAMANTO BALE MANAGEMENT SYSTEM")
        print("1. Add New Bale")
        print("2. Sell Bale")
        print("3. View Stock Report")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_bale()
        elif choice == "2":
            sell_bale()
        elif choice == "3":
            view_stock()
        elif choice == "4":
            print("👋 Exiting system. Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
