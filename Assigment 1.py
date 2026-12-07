class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom = bottom_floor
        self.top = top_floor
        self.floor = bottom_floor

    def floor_up(self):
        if self.floor < self.top:
            self.floor += 1
            print(f"Floor {self.floor}")

    def floor_down(self):
        if self.floor > self.bottom:
            self.floor -= 1
            print(f"Floor {self.floor}")

    def go_to_floor(self, target):
        while self.floor < target:
            self.floor_up()
        while self.floor > target:
            self.floor_down()


h = Elevator(1, 10)
h.go_to_floor(5)
h.go_to_floor(h.bottom)