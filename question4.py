import random

class Car:
    def __init__(self, name, maxs):
        self.name = name
        self.maxs = maxs
        self.speed = 0
        self.dist = 0

    def drive(self, h):
        self.dist = self.dist + self.speed * h


class Race:
    def __init__(self, name, km, cars):
        self.name = name
        self.km = km
        self.cars = cars

    def hour_passes(self):
        for c in self.cars:
            change = random.randint(-10, 15)
            c.speed = c.speed + change

            if c.speed < 0:
                c.speed = 0
            if c.speed > c.maxs:
                c.speed = c.maxs

            c.drive(1)

    def print_status(self):
        print("name speed dist")
        for c in self.cars:
            print(c.name, c.speed, c.dist)

    def race_finished(self):
        for c in self.cars:
            if c.dist >= self.km:
                return True
        return False