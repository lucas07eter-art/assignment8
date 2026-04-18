class Elevator:
    def __init__(self, b, t):
        self.bottom = b
        self.top = t
        self.now = b

    def floor_up(self):
        self.now = self.now + 1
        print("now at", self.now)

    def floor_down(self):
        self.now = self.now - 1
        print("now at", self.now)

    def go_to_floor(self, x):
        while self.now < x:
            self.floor_up()
        while self.now > x:
            self.floor_down()


# test
e = Elevator(1, 10)
e.go_to_floor(5)
e.go_to_floor(1)