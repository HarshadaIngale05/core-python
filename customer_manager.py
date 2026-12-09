import csv
import os
from customer import Customer

class CustomerManager:

    def __init__(self):
        self.filename = "customers.csv"
        self.create_file()

# Create CSV file with headers        

    def create_file(self):
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                   "ID", "Name", "Email", "Phone", "City"
                ])
                
# Read all customer records

    def read_customers(self):
        with open(self.filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

# Write all customer records

    def write_customers(self, customers):
        fieldnames = ["ID", "Name", "Email", "Phone", "City"]

        with open(self.filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(customers)

# Find and return a customer record

    def search_customer_return(self, cid):
        cid = cid.strip()

        for row in self.read_customers():
            if row["ID"].strip() == cid:
                return row

        return None

# Add a new customer  

    def add_customer(self, customer):
        cid = customer.get_cid().strip()

        if not cid:
            print("Customer ID cannot be empty")
            return

        if self.search_customer_return(cid):
            print("Duplicate Customer ID! Customer already exists")
            return

        customers = self.read_customers()
        customers.append(customer.to_dict())

        self.write_customers(customers)

        print("Customer Added Successfully!")

# Display all customers

    def view_customers(self):
        customers = self.read_customers()

        if not customers:
            print("No customer records found")
            return

        print("\n======CUSTOMER RECORDS======")   

        for row in customers:
            customer = Customer(
                row["ID"],
                row["Name"],
                row["Email"],
                row["Phone"],
                row["City"]
            )
        customer.display()

# Search for a customer

    def search_customer(self, cid):
        row = self.search_customer_return(cid)

        if row:
            customer = Customer(
                row["ID"],
                row["Name"],
                row["Email"],
                row["Phone"],
                row["City"]
            ) 
           
            print("\nCustomer Found!")
            customer.display()

        else:
            print("Customer not Found!") 


# Update an existing customer

    def update_customer(self, cid):
        customers = self.read_customers()

        for row in customers:

            if row["ID"].strip() == cid.strip():

                print("\nEnter Updated Details")

                name = input("Enter New Name: ").strip()
                email = input("Enter New Email: ").strip()
                phone = input("Enter New Phone: ").strip()
                city = input("Enter New City: ").strip()

                if not name or not email or not phone or not city:
                    print("All text fields are required")
                    return

                if not phone.isdigit() or len(phone) != 10:
                    print("Enter a valid 10-digit phone number.")
                    return

                row["Name"] = name
                row["Email"] = email
                row["Phone"] = phone
                row["City"] = city

                self.write_customers(customers)

                print("Customer Updated Successfully!")
                return

        print("Customer Not Found!")

# Delete a customer

    def delete_customer(self, cid):
        customers = self.read_customers()

        updated_customers = [
            row for row in customers
            if row["ID"].strip() != cid.strip()
        ]

        if len(customers) == len(updated_customers):
            print("Customer Not Found!")
            return

        self.write_customers(updated_customers)

        print("Customer Deleted Successfully!")



