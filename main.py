
from customer import Customer
from customer_manager import CustomerManager

manager = CustomerManager()


def main():

    while True:

        print("\n========== CUSTOMER MANAGEMENT SYSTEM ==========")
        print("1. Add Customer")
        print("2. View All Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        try:

            if choice == "1":

                cid = input("Enter Customer ID: ").strip()
                name = input("Enter Name: ").strip()
                email = input("Enter Email: ").strip()
                phone = input("Enter Phone: ").strip()
                city = input("Enter City: ").strip()

                if not cid or not name or not email or not phone or not city:
                    print("All text fields are required.")
                    continue

                if not phone.isdigit() or len(phone) != 10:
                    print("Enter a valid 10-digit phone number.")
                    continue

                customer = Customer(cid, name, email, phone, city)

                manager.add_customer(customer)

            elif choice == "2":

                manager.view_customers()

            elif choice == "3":

                cid = input("Enter Customer ID: ").strip()
                manager.search_customer(cid)

            elif choice == "4":

                cid = input("Enter Customer ID to Update: ").strip()
                manager.update_customer(cid)

            elif choice == "5":

                cid = input("Enter Customer ID to Delete: ").strip()
                manager.delete_customer(cid)

            elif choice == "6":

                print("Thank You! Application Closed.")
                break

            else:

                print("Invalid Choice! Please select 1 to 6.")

        except ValueError:

            print("Invalid Numeric Input! Please enter valid numbers.")

        except OSError as error:

            print("File Error:", error)


if __name__ == "__main__":
    main()
