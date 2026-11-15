class Customer:
    next_id = 1001
    def __init__(self, last_name, phone_number):
        self.customer_id = Customer.next_id
        Customer.next_id += 1
        self.last_name = last_name
        self.phone_number = phone_number

    def display(self):
        print(f"Customer ID {self.customer_id}")
        print(f"Last Name {self.last_name}")
        print(f"Phone Number {self.phone_number}")