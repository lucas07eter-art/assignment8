cars = []

for i in range(10):
    name = "car" + str(i)
    maxs = random.randint(100, 200)
    c = Car(name, maxs)
    cars.append(c)

r = Race("Grand Demolition Derby", 8000, cars)

h = 0

while r.race_finished() == False:
    r.hour_passes()
    h = h + 1

    if h % 10 == 0:
        print("after", h, "hours")
        r.print_status()

print("final result")
r.print_status()