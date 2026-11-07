# Display a ladder with the number of steps given.
def display_ladder(steps):
    # Each loop prints one ladder step and its rung.
    for step in range(steps):
        print("| |")
        print("***")

    # Print the two sides once more to finish the ladder.
    print("| |")


# Ask the player how many steps the ladder should have.
def create_ladder():
    steps = int(input("How many steps remain? "))
    display_ladder(steps)


# Start the ladder program.
create_ladder()
