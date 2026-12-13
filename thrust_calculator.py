
def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Enter a number greater than 0.")
        except ValueError:
            print("That's not a number, try again.")
motor_count = int(get_positive_number("Number of motors: "))
drone_weight = get_positive_number("Drone weight (g): ")
thrusts=[]
for i in range(motor_count):
    value=float(input(f"Enter thrust for motor "+str(i+1)+": "))
    thrusts.append(value)

total_thrust = sum(thrusts)
ratio = total_thrust / drone_weight
print("Total thrust:", total_thrust, "g")
print("Weakest motor:", min(thrusts), "g")
print("Strongest motor:", max(thrusts), "g")

if max(thrusts) > 1.2 * min(thrusts):
    print("Warning: motors are unbalanced!")
print("Thrust-to-weight ratio:", round(ratio, 2))

if ratio >= 2:
    print("Flies comfortably.")
elif ratio >= 1.5:
    print("Flies, but struggles with extra payload.")
elif ratio > 1:
    print("Barely lifts off, can't hold altitude well.")
else:
    print("Cannot lift off.")

if ratio > 1:
    payload = total_thrust / 2 - drone_weight   
    print("Max payload at 2:1 ratio:", max(payload, 0), "g")