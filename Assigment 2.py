class Elevator:
    def __init__(self, bottom_floor: int, top_floor: int):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = bottom_floor

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
            print(f"Elevator is now at floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
            print(f"Elevator is now at floor {self.current_floor}")

    def go_to_floor(self, destination_floor: int):
        if destination_floor < self.bottom_floor or destination_floor > self.top_floor:
            print(
                f"Floor {destination_floor} is out of range "
                f"({self.bottom_floor}-{self.top_floor})."
            )
            return

        while self.current_floor < destination_floor:
            self.floor_up()
        while self.current_floor > destination_floor:
            self.floor_down()


class Building:
    def __init__(self, bottom_floor: int, top_floor: int, num_elevators: int):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = [
            Elevator(bottom_floor, top_floor) for _ in range(num_elevators)
        ]

    def run_elevator(self, elevator_number: int, destination_floor: int):
        if 1 <= elevator_number <= len(self.elevators):
            print(f"\n--- Running Elevator {elevator_number} to floor {destination_floor} ---")
            self.elevators[elevator_number - 1].go_to_floor(destination_floor)
        else:
            print(f"Elevator {elevator_number} does not exist in this building.")


if __name__ == "__main__":
    building = Building(bottom_floor=1, top_floor=10, num_elevators=3)

    building.run_elevator(1, 5)
    building.run_elevator(2, 8)
    building.run_elevator(1, 1)