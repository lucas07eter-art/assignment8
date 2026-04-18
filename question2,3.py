class Building:
    def __init__(self, b, t, n):
        self.bottom = b
        self.elevators = []

        for i in range(n):
            e = Elevator(b, t)
            self.elevators.append(e)

    def run_elevator(self, num, floor):
        self.elevators[num].go_to_floor(floor)

    def fire_alarm(self):
        print("fire alarm!!!")
        for e in self.elevators:
            e.go_to_floor(self.bottom)


# test
b = Building(1, 10, 2)
b.run_elevator(0, 6)
b.fire_alarm()