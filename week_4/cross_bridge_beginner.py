# This function shows each step crossed on the bridge.
def cross_bridge(distance):
    # range(1, distance + 1) counts from step 1 up to distance.
    for step in range(1, distance + 1):
        print("Crossed step", step)

    # Check whether the bridge is collapsing after the steps are crossed.
    if distance > 5:
        print("The bridge is collapsing!")
    else:
        print("we must keep going!")


# Try crossing a short bridge and a longer bridge.
cross_bridge(3)
cross_bridge(6)



def cross_bridge(distance):
    for step in range(distance):
        print("Crossed step")

    if distance > 5:
        print("The bridge is collapsing!")
    else:
        print("we must keep going!")


cross_bridge(3)
cross_bridge(6)