class Rental:
    """Represents an equipment rental transaction."""
    next_id = 5001

    def __init__(self, customer_id, skis_rented, snowboards_rented, hours, is_closed=False):
        """Creates a rental with a unique ID, customer ID, item counts, and hours."""
        self.rental_id = Rental.next_id
        Rental.next_id += 1
        self.customer_id = customer_id
        self.skis_rented = skis_rented
        self.snowboards_rented = snowboards_rented
        self.hours = hours
        self.is_closed = is_closed

    def calculate_cost(self):
        """Returns total rental cost ($15/hr per ski, $10/hr per snowboard)."""
        return ((self.skis_rented * 15) + (self.snowboards_rented * 10)) * self.hours

    def display(self):
        """Prints the rental's details and status."""
        status = "Closed (Returned)" if self.is_closed else "Open (Checked Out)"
        print("-" * 35)
        print(f"Rental ID         : {self.rental_id}")
        print(f"Customer ID       : {self.customer_id}")
        print(f"Skis Rented       : {self.skis_rented}")
        print(f"Snowboards Rented : {self.snowboards_rented}")
        print(f"Hours             : {self.hours}")
        print(f"Total Cost        : ${self.calculate_cost():.2f}")
        print(f"Status            : {status}")
        print("-" * 35)