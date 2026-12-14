from shop import Shop


def get_int_input(prompt):
    """Prompts the user and returns a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_float_input(prompt):
    """Prompts the user and returns a valid float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def handle_add_customer(shop):
    """Asks for customer info and adds them to the shop."""
    last_name = input("Enter customer's last name: ").strip()
    phone_number = input("Enter customer's phone number: ").strip()
    if not last_name or not phone_number:
        print("Error: Last name and phone number cannot be blank.")
        return
    shop.add_customer(last_name, phone_number)


def handle_display_customer(shop):
    """Finds and displays a customer by ID."""
    customer_id = get_int_input("Enter Customer ID: ")
    customer = shop.find_customer(customer_id)
    if customer is None:
        print(f"No customer found with ID {customer_id}.")
    else:
        customer.display()


def handle_display_customer_rentals(shop):
    """Displays all rentals for a given customer ID."""
    customer_id = get_int_input("Enter Customer ID: ")
    customer = shop.find_customer(customer_id)
    if customer is None:
        print(f"No customer found with ID {customer_id}.")
        return

    rentals = shop.find_rentals_for_customer(customer_id)
    if not rentals:
        print(f"Customer {customer.last_name} (ID: {customer_id}) has no rentals.")
        return

    print(f"\n=== RENTALS FOR {customer.last_name.upper()} (ID: {customer_id}) ===")
    for rental in rentals:
        rental.display()


def handle_new_rental(shop):
    """Prompts for rental details and creates a new rental."""
    has_id = input("Does the customer already have a Customer ID? (y/n): ").strip().lower()
    if has_id != "y":
        print("Please use Option 1 ('Add a new customer') first to get a Customer ID.")
        return

    customer_id = get_int_input("Enter Customer ID: ")
    if shop.find_customer(customer_id) is None:
        print(f"Customer ID {customer_id} does not exist. Use Option 1 to register first.")
        return

    skis = get_int_input("Enter number of skis to rent ($15/hr): ")
    snowboards = get_int_input("Enter number of snowboards to rent ($10/hr): ")
    hours = get_float_input("Enter number of rental hours: ")
    shop.new_rental(customer_id, skis, snowboards, hours)


def handle_return_rental(shop):
    """Prompts for a rental ID and completes the return."""
    rental_id = get_int_input("Enter Rental ID to return: ")
    shop.complete_rental(rental_id)


def testing_demo():
    """Creates 3 customers, processes rentals and returns, and displays results."""
    print("\n" + "=" * 45)
    print("RUNNING AUTOMATED TESTING DEMO")
    print("=" * 45)

    demo_shop = Shop(20, 15)
    demo_shop.display_inventory()

    print("\n--- Adding 3 Customers ---")
    c1 = demo_shop.add_customer("Smith", "555-123-4567")
    c2 = demo_shop.add_customer("Johnson", "555-987-6543")
    c3 = demo_shop.add_customer("Williams", "555-246-8135")

    print("\n--- Displaying Customer Info ---")
    c1.display()

    print("\n--- Creating Rentals ---")
    r1 = demo_shop.new_rental(c1.customer_id, 2, 1, 4)
    r2 = demo_shop.new_rental(c2.customer_id, 0, 3, 2)
    r3 = demo_shop.new_rental(c3.customer_id, 4, 2, 5)

    demo_shop.display_inventory()
    demo_shop.display_open_rentals()

    print("\n--- Returning Rentals ---")
    if r1:
        demo_shop.complete_rental(r1.rental_id)
    if r2:
        demo_shop.complete_rental(r2.rental_id)
        demo_shop.complete_rental(r2.rental_id)

    print("\n--- Checking Rentals for Customer 1 ---")
    for r in demo_shop.find_rentals_for_customer(c1.customer_id):
        r.display()

    demo_shop.display_open_rentals()
    demo_shop.display_inventory()
    demo_shop.display_statistics()

    print("=" * 45)
    print("TESTING DEMO COMPLETE")
    print("=" * 45 + "\n")


def main():
    """Runs the main interactive menu loop."""
    shop = Shop(25, 20)

    while True:
        print("\n=== SKI & SNOWBOARD RENTAL SHOP MENU ===")
        print("1. Add a new customer")
        print("2. Display customer information")
        print("3. Display all rentals for a customer")
        print("4. Display all OPEN rentals")
        print("5. Make a new rental")
        print("6. Return a rental")
        print("7. Display current inventory")
        print("8. See aggregate statistics")
        print("9. Run testing_demo()")
        print("0. Exit")

        choice = input("Select an option (0-9): ").strip()

        if choice == "1":
            handle_add_customer(shop)
        elif choice == "2":
            handle_display_customer(shop)
        elif choice == "3":
            handle_display_customer_rentals(shop)
        elif choice == "4":
            shop.display_open_rentals()
        elif choice == "5":
            handle_new_rental(shop)
        elif choice == "6":
            handle_return_rental(shop)
        elif choice == "7":
            shop.display_inventory()
        elif choice == "8":
            shop.display_statistics()
        elif choice == "9":
            testing_demo()
        elif choice == "0":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose a number between 0 and 9.")


if __name__ == "__main__":
    main()