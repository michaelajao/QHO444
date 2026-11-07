# Task: Escape the boulder in the cave
# We create a function called escape_by that takes 1 parameter: plan
# The function checks the plan and displays the correct message.

def escape_by(plan):
    # Check if the plan is "jumping over"
    if plan == "jumping over":
        print("We cannot escape that way! The boulder is too big!")
    # Otherwise, check if the plan is "running around"
    elif plan == "running around":
        print("We cannot escape that way! The boulder is moving too fast!")
    # Otherwise, check if the plan is "cross bridge ahead"
    elif plan == "cross bridge ahead":
        print("That might just work! Let's go!")
    # Otherwise, for any other plan
    else:
        print("We cannot escape that way! The boulder is in the way!")


# Call the function three times with different plans
escape_by("jumping over")
escape_by("running around")
escape_by("cross bridge ahead")
