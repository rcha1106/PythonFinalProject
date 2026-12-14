from customer import Customer
from rental import Rental


class Shop:
    """Manages shop inventory, customers, rentals, and statistics."""

    def __init__(self, num_skis, num_snowboards):
        """Initializes the shop with starting ski and snowboard counts."""
        self.num_skis = 0
        self.num_snowboards = 0
        self.customers = []
        self.rentals = []
        self.total_income = 0.0
        self.completed_rentals = 0
        self.setup_inventory(num_skis, num_snowboards)

    def setup_inventory(self, num_skis, num_snowboards):
        """Sets available ski and snowboard inventory counts."""
        self.num_skis = num_skis
        self.num_snowboards = num_snowboards

    def find_customer(self, customer_id):
        """Takes a customer ID and returns the matching Customer, or None."""
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def find_rental(self, rental_id):
        """Takes a rental ID and returns the matching Rental, or None."""
        for rental in self.rentals:
            if rental.rental_id == rental_id:
                return rental
        return None

    def find_rentals_for_customer(self, customer_id):
        """Takes a customer ID and returns a list of all their rentals."""
        matching = []
        for rental in self.rentals:
            if rental.customer_id == customer_id:
                matching.append(rental)
        return matching

    def add_customer(self, last_name, phone_number):
        """Creates a new customer, adds them to the list, and returns the Customer."""
        new_cust = Customer(last_name, phone_number)
        self.customers.append(new_cust)
        print(f"Customer added! Customer ID: {new_cust.customer_id}")
        return new_cust

    def new_rental(self, customer_id, skis_rented, snowboards_rented, hours):
        """Validates inventory and customer ID, updates stock, and returns the new Rental (or None)."""
        customer = self.find_customer(customer_id)
        if customer is None:
            print(f"Error: Customer ID {customer_id} not found.")
            return None

        if skis_rented < 0 or snowboards_rented < 0 or (skis_rented == 0 and snowboards_rented == 0):
            print("Error: Must rent at least 1 item and quantities cannot be negative.")
            return None

        if hours <= 0:
            print("Error: Rental duration must be greater than 0 hours.")
            return None

        if skis_rented > self.num_skis or snowboards_rented > self.num_snowboards:
            print(f"Insufficient inventory! Available: {self.num_skis} skis, {self.num_snowboards} snowboards.")
            return None

        rental = Rental(customer_id, skis_rented, snowboards_rented, hours)
        self.rentals.append(rental)
        self.num_skis -= skis_rented
        self.num_snowboards -= snowboards_rented
        print(f"Rental created successfully! Rental ID: {rental.rental_id}")
        return rental

    def complete_rental(self, rental_id):
        """Marks an open rental closed, restocks items, adds income, and returns True if successful."""
        rental = self.find_rental(rental_id)
        if rental is None:
            print(f"Error: Rental ID {rental_id} not found.")
            return False

        if rental.is_closed:
            print(f"Rental ID {rental_id} is already completed.")
            return False

        cost = rental.calculate_cost()
        rental.is_closed = True
        self.num_skis += rental.skis_rented
        self.num_snowboards += rental.snowboards_rented
        self.total_income += cost
        self.completed_rentals += 1
        print(f"Rental ID {rental_id} completed! Total charge: ${cost:.2f}")
        return True

    def display_open_rentals(self):
        """Prints all currently open rentals."""
        open_rentals = [r for r in self.rentals if not r.is_closed]
        if not open_rentals:
            print("There are currently no open rentals.")
            return

        print(f"\n=== OPEN RENTALS ({len(open_rentals)}) ===")
        for rental in open_rentals:
            rental.display()

    def display_inventory(self):
        """Prints current available skis and snowboards."""
        print("\n=== CURRENT INVENTORY ===")
        print(f"Available Skis       : {self.num_skis}")
        print(f"Available Snowboards : {self.num_snowboards}")
        print("=" * 25)

    def display_statistics(self):
        """Prints total income, total customers, and rental counts."""
        open_count = sum(1 for r in self.rentals if not r.is_closed)
        print("\n=== SHOP STATISTICS ===")
        print(f"Total Income       : ${self.total_income:.2f}")
        print(f"Total Customers    : {len(self.customers)}")
        print(f"Completed Rentals  : {self.completed_rentals}")
        print(f"Active Open Rentals: {open_count}")
        print("=" * 23)