#####task1 python_mind#####
import random 
posture = random.choice(["sitting", "standing"]) 
direction = random.choice(["left", "right", "facing"])
distance = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9,10]) 
print(f"Start State -> Posture: {posture}, Direction: {direction}, Distance: {distance}")
if posture == "sitting":
    if direction == "left":
        print("Action: Stand up and turn left")
        while distance > 0:
            print(f"Action: Move forward {distance} steps")
            distance -= 1
            if distance == 0:
                print("Action: Stop moving")
    elif direction == "right":
        print("Action: Stand up and turn right")
        while distance > 0:
            print(f"Action: Move forward {distance} steps")
            distance -= 1
            if distance == 0:
                print("Action: Stop moving")
    else:
        print("Action: Stand up and face forward")
        while distance > 0:
            print(f"Action: Move forward {distance} steps")
            distance -= 1
            if distance == 0:
                print("Action: Stop moving")
elif posture == "standing":
    if direction == "left":
        print("Action: Turn left")
        while distance > 0:
            print(f"Action: Move forward {distance} steps")
            distance -= 1
            if distance == 0:
                print("Action: Stop moving")
    elif direction == "right":
        print("Action: Turn right")
        while distance > 0:
            print(f"Action: Move forward {distance} steps")
            distance -= 1
            if distance == 0:
                print("Action: Stop moving")
    else:
        print("Action: Face forward")
        while distance > 0:
            print(f"Action: Move forward {distance} steps")
            distance -= 1
            if distance == 0:
                print("Action: Stop moving")