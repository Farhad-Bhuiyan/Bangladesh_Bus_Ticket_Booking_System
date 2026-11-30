class Bus:
    def __init__(self, number, route,total_seats):
        self.number = number
        self.route = route
        self.total_seats = int(total_seats)
        self.booked_seats = 0
        
    def available_seats(self):
        return self.total_seats - self.booked_seats
    
    def book_seat(self, count_of_seat):
        if self.available_seats() > count_of_seat:
            self.booked_seats += count_of_seat
        else:
            print("There is not enough seats in this bus")
    
     