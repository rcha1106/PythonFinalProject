from customer import Customer 
from rental import Rental

class Shop:
    def __init__(self, num_skis, num_snowboards):
        self.num_skis = num_skis
        self.num_snowboards = num_snowboards
        self.customers = []
        self.rentals = []
        self.total_income = 0.0
        self.completed_rentals = 0
        self.setup_inventory(num_skis, num_snowboards)

    def setup_inventory(self, num_skis, num_snowboards):
        self.num_skis = num_skis
        self.num_snowboards = num_snowboards

    def find_customer(self, customer_id):
       

        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def find_rental(self, rental_id):
       

        for rental in self.rentals:
            if rental.rental_id == rental_id:
                return rental
        return None

    def find_rentals_for_customer(self, customer_id):
        matching = []

        for rental in self.rentals:
            if rental.customer_id == customer_id:
                matching.append(rental)
        return matching

    def add_customer(self, last_name, phone_number):
        customer1 = Customer(last_name, phone_number)
        self.customers.append(customer1)
        print(f"Customer added! Customer ID: {customer1.customer_id}")