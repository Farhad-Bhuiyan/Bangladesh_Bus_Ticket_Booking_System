from bus_system import BusSystem


class Admin:
    def __init__(self, username,password):
        self.username = username
        self.password = password
        
    def add_bus(number, route, seats):  
        bus_system.add_bus(number,route,seats)
        
    def login(self,username, password):
        if self.username == username and self.password == password:
            print("Successfully login")
            return True
        else:
            print("Failed to login")
            return False