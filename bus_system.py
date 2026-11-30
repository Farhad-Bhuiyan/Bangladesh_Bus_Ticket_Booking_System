from bus import Bus
from passenger import Passenger
class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []
        
    def find_bus(self, bus_number):
        for bus in self.buses:
            if bus.number == bus_number:
                return bus
        return None
        
    def add_bus(self,number, route, seats):
        bus = self.find_bus(number)
        if bus is None:
            new_bus = Bus(number=number,route=route,total_seats=seats)
            self.buses.append(new_bus)
            print("Bus Successfully added")
        else:
            print("Bus is already registered")

    def book_ticket(self,bus_number, name, phone): 
        bus = self.find_bus(bus_number=bus_number,buses = self.buses)
        if bus is None:
            print("Bus not found")
        else:
            if bus.book_seat():
                customer = Passenger(name, phone, bus)
                self.passengers.append(customer)
                print("Ticket Booked Successfully!!")
                print("Passenger Name: ",customer.name)
                print("Passenger Phone: ",customer.phone)
                print("Passenger Bus Number: ",customer.bus.number)
                print("Bus Route: ",customer.bus.route)
            else:
                print("Sorry!!,No seat available")
            
    def show_buses(self):
        
        if len(self.buses) == 0:
            print("There is no resisted bus")
        else:
            print("Bus Information!!!")
            for bus in self.buses:
                print("Bus Number: ",bus.number)
                print("Bus Route: ",bus.route)
                print("Total Seats: ",bus.total_seats)
                print("Booked Seats: ",bus.booked_seats)
                print("Available seats: ",bus.available_seats())
                print("--------------------------")            