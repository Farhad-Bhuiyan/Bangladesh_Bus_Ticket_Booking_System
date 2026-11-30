from bus_system import BusSystem
from admin import Admin

admin = Admin("admin","1234")
bus_sys = BusSystem()

def admin_menu():
    
    while True:
        print("Admin Menu!!!")
        print("1. Add Bus")
        print("2. View all buses")
        print("3. Logout")
        try:
            choice = int(input("Enter Your Choice: "))
        except:
            print("give valid choice.")
            continue
        if choice == 1:
            number = input("Enter the bus number: ")
            route = input("Enter the bus route: ")
            try:
                seats = int(input("Enter total seats: "))
            except:
                print("Please valid number of seats.")
                continue
                
            admin.add_bus(number,bus_sys, route, seats)
                
        elif choice == 2:
            bus_sys.show_buses()
        elif choice == 3:
            print("Admin logout")
            break
        else:
            print("Please enter a valid input")


def user_menu():
    while True:
        print("Welcome to Bangladesh Bus Ticket Booking System!!")  
        print("1. Admin Login")
        print("2. Book Ticket")
        print("3. View Buses")
        print("4. Exit")
        try:
            choice = int(input("Enter Your Choice: "))
        except:
            print("give valid choice") 
            continue  
        if choice == 1:
            name = input("Enter admin name: ")
            password = input("Enter admin password: ")
            if admin.login(name,password):
                admin_menu()
        elif choice == 2:
            number = input("Enter the bus number: ")
            name = input("Enter Passenger name: ")
            phone = input("Enter phone number: ")
            bus_sys.book_ticket(number, name, phone)
        elif choice == 3:
            bus_sys.show_buses()
        elif choice == 4:
            print("Thanks for using this system")
            break
        else:
            print("Please Enter a valid input")
        
    
user_menu()
             