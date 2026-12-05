import csv

with open("movies.csv") as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',', quotechar='"')
    for row in csv_reader:
        print(row[0])
        
import os


path = os.getcwd()
print(f"Current Working Directory: {path}")

for file in os.listdir(path):
    print(file)
    
    
def cwd():
    path = os.getcwd()
    print(f"The Current Working Directory: {path}")
    
    print("The Directory contains the following files:")
    for file in os.listdir(path):
        print(file)
        
def run():
    print("processing...")
    cwd()
    
if __name__ == "__main__":
    run()
    
    
    
    
wedding = {"Cake": 1, "Car": 1, "Ribbons": 100}
wedding["Guests"] = 30


for key, value in wedding.items():
    print(f"{key}: {value}")
    
s = {1, 2, 2, 3, 3, 3}
print(len(s))
d = {"a": 1}
d["a"] = 5
print(d)