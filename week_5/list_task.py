def directions():
    steps = ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]
    return steps

def run_task1():
    display = directions()
    print(display)
    
run_task1()
    
def movement():
    path = ["Move Forward", 10, "Move Backward", 5, "Move Left", 3, "Move Right", 1] 
    return path

def run_task2():
    print("Moving.......")
    
    steps = movement()
    print(steps)
    for i in range(len(steps)):
        print(steps[i])
    # "{direction} for {steps} steps" 
    for item in range(len(steps)):
        if item % 2 == 0:
            direction = steps[item]
            step_count = steps[item + 1]
            print(f"{direction} for {step_count} steps")
        
        
    for item in range(0, len(steps),2):
        direction = steps[item]
        step_count = steps[item + 1]
        print(f"{direction} for {step_count} steps")
        
        
        
def directions():
    return ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]

def menu():
    steps = directions()
    for index in range(len(steps)):
        print(f"{index}: {steps[index]}")

menu()
if __name__ == "__main__":
    # run_task1()
    # run_task2()
    menu()




# steps = ["Forward", 1, "Back", 1, "Left", 1, "Right", 1]



# import array as arr
# # Creating an array of integers
# a = arr.array('i', [1, 2, 3])
# print("Array:", a)


fruits = ["apple", "banana", "cherry", "banana"]

for fruit in fruits:
    print(fruit)
    
for index in range(len(fruits)):
    fruit = fruits[index]
    print(f"{fruit} is at index {index}.")
    

person = ("Bob", 40, "Lecturer")



temperatures = (19, 23, 21, 21, 20, 18, 22)

# Concatenate tuples (this creates a new tuple)
all_temperatures = temperatures + (20, 21)
print(all_temperatures)

# Repeat a tuple
print(temperatures * 2)

# Check membership of a tuple
print(20 in temperatures)
    
print(f"The lowest temperature is: {min(temperatures)}")
print(f"The highest temperature is: {max(temperatures)}")


# fruits.append("Mango")
# fruits.insert(2, "carrot")

# len(fruits)

# fruits.pop()

# fruits.remove("banana")
# print(fruits)


# for fruit in fruits:
#     print(fruit)
    

# numbers = [1, 2, 3, 4, 5]

# print(max(numbers))
# print(min(numbers))

basket = []


basket.append("dog")
basket.append("cat")
basket.append("hammer")
basket.append("nails")


print(basket[2])

if "hammer" in basket:
    print(True)


basket.index("hammer")
print(basket)




