class Elevator:
    def __init__(self, floor):
        self.floor = floor

    def go_to_floor(self, floor):
        self.floor = floor

    def fire_alarm(self):
        self.floor = 0


# Main program
elevator1 = Elevator(5)
elevator2 = Elevator(3)
elevator3 = Elevator(7)

# Fire alarm
elevator1.fire_alarm()
elevator2.fire_alarm()
elevator3.fire_alarm()

print("Elevator 1 is on floor:", elevator1.floor)
print("Elevator 2 is on floor:", elevator2.floor)
print("Elevator 3 is on floor:", elevator3.floor)