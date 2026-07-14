class Train:
    def __init__(self, name, seats, fare):
        self.name, self.seats, self.fare = name, seats, fare

    def book_ticket(self):
        if self.seats > 0:
            self.seats -= 1
            print(f"Booked in {self.name}, Seats left: {self.seats}")
        else:
            print("No seats available!")

    def get_status(self): print(f"Seats available: {self.seats}")
    def get_fare_info(self): print(f"Fare: ₹{self.fare}")


t = Train("Intercity Express", 3, 150)
t.get_status(); t.get_fare_info(); t.book_ticket(); t.book_ticket(); t.get_status()
