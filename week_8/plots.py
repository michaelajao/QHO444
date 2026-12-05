import matplotlib.pyplot as plt

def display_line(x, y):
    plt.plot(x, y)
    plt.show()
    
def run_task1():
    x_values = [1, 2, 3, 4, 5]
    y_values = [1, 4, 9, 16, 25]
    display_line(x_values, y_values)
    
# if __name__ == "__main__":
#     run_task1()
    

def small():
    # function should display a small square using a line plot red dotted line with circle markers.
    x = [3, 3, 4, 4, 3]
    y = [3, 4, 4, 3, 3]
    plt.plot(x, y, 'ro:')

    
    
def medium():
    #The function should display a medium square around the small square using a line plot.The line should be a green dashed line with square markers.
    x = [2, 2, 5, 5, 2]
    y = [2, 5, 5, 2, 2]
    plt.plot(x, y, 'gs--')

    
"""
The third function should be named large and should have no parameters.
The function should display a large square around the medium square using a line plot.
The line should be a blue solid line with pentagon markers.
"""


def large():
    # The function should display a large square around the medium square using a line plot.
    # The line should be a blue solid line with pentagon markers.
    x = [1, 1, 6, 6, 1]
    y = [1, 6, 6, 1, 1]
    plt.plot(x, y, 'bp-')

    
# # put them on the same plot
# if __name__ == "__main__":
#     small()
#     medium()
#     large()
#     plt.show()
    
    

def coordinate():
    x = input("Please enter an X value: ")
    y = input("Please enter a Y value: ")
    return [x, y]

def path():
    print("Retrieving path.....")
    x_value = []
    y_value= []
    for i in range(4):
        data = coordinate()
        x_value.append(data[0])
        y_value.append(data[1])
    return x_value, y_value
    
def run_task3():
    values = path()
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    
    plt.plot(values[0], values[1], 'ro--')
    plt.show()
    

if __name__ == "__main__":
    run_task3()
    
# import matplotlib.pyplot as plt

# days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# cups = [42, 38, 45, 50, 61, 88, 70]

# plt.bar(days, cups)
# plt.title("Coffees sold this week")
# plt.xlabel("Day")
# plt.ylabel("Cups")
# plt.show()


class Person:
    def __init__(self, name, age=0, weight=0):
        self.name = name
        self.age = age
        self.weight = weight
 
    def display(self):
        print(f"{self.name} is {self.age} years old and weighs {self.weight}kg")
        
    def like(self, activity):
        print(f"{self.name} likes {activity}")
        
    @staticmethod
    def greet():
        print("Hello!")


Michael = Person("Michael Ajao", 30, 70)
Michael.display()
Michael.like("reading")

samantha = Person("samantha king", 80, 180)
samantha.display()
samantha.like("swimming")
samantha.greet()
Michael.greet()
Person.greet()

