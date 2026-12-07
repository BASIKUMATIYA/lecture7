
class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.floor = bottom

    def go_to_floor(self, floor):
        if self.bottom <= floor <= self.top:
            self.floor = floor
            print("Elevator is now on floor", self.floor)
        else:
            print("Invalid floor!")


class Building:
    def __init__(self, bottom, top, number_of_elevators):
        self.elevators = []

        for i in range(number_of_elevators):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)

    def run_elevator(self, elevator_number, destination):
        elevator = self.elevators[elevator_number - 1]
        elevator.go_to_floor(destination)


# Main program
building = Building(1, 10, 3)

building.run_elevator(1, 5)
building.run_elevator(2, 8)
building.run_elevator(3, 3)
