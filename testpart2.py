motor_thrust = float(input("Thrust per motor (g): "))
motor_count = int(input("Number of motors: "))
drone_weight = float(input("Drone weight (g): "))

total_thrust = motor_thrust * motor_count
ratio = total_thrust / drone_weight
print("Total thrust:", total_thrust, "g")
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