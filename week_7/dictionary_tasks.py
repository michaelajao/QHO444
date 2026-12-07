# def pattern():
#     sequences = {"Short Sequence":3, "Medium Sequence":2, "Long Sequence":1}
#     return sequences

# def run():
#     print(pattern())
    
# run()
    
    
# wedding = {"Cake":1, "Car":1, "Ribbons":100}
# for key in wedding.keys():
#     print(key)
    
    
    
def display_keys(data):
    print("Keys:")
    for key in data.keys():
        print(key)
        
def display_values(data):
    print("Values:")
    for value in data.values():
        print(value)
        
def display_items(data):
    print("pairs:")
    for key, value in data.items():
        print(f"{key}: {value}")
        
def run():
    data = {'Short Sequence':3, 'Medium Sequence':2, 'Long Sequence':1}
    display_keys(data)
    display_values(data)
    display_items(data)
    
    
run()
    
    
    
# wedding = {
#     "items":{"Cake":1, "Car":1, "Ribbons":100},
#     "people":{"guests":30}
# }

# for key, value in wedding.items():
#     print(f"{key}: {value}")



def short_pattern():
    pattern = {
        "sequence":"101",
        "occurrences":5
    }
    return pattern

def medium_pattern():
    pattern = {
        "sequence":"111000",
        "occurrences":25
    }
    return pattern

def long_pattern():
    pattern = {
        "sequence":"1100110011001100",
        "occurrences":50
    }
    return pattern


def run_task3():
    print("Analyzing patterns........")
    short = short_pattern()
    medium = medium_pattern()
    long = long_pattern()
    
    print("Short Pattern:", short)
    print("Medium Pattern:", medium)
    print("Long Pattern:", long)
    
run_task3()