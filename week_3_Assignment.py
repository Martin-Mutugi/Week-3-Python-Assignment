def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    Applies discount only if it's 20% or higher.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

def display_menu():
    print("\n Discount Calculator Menu")
    print("1. Calculate Discounted Price")
    print("2. Exit")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1 or 2): ")

        if choice == "1":
            try:
                price = float(input("Enter the original price: Ksh "))
                discount_percent = float(input("Enter the discount percentage: "))
                
                final_price = calculate_discount(price, discount_percent)
                
                if discount_percent >= 20:
                    print(f"\n Discount applied! Final price: Ksh {final_price:.2f}")
                else:
                    print(f"\n Discount too low. Original price remains: Ksh {price:.2f}")
            except ValueError:
                print(" Invalid input. Please enter numeric values.")
        elif choice == "2":
            print(" Exiting the program. Have a great day!")
            break
        else:
            print(" Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()
