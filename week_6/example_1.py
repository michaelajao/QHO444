import csv
with open("../data/data.csv") as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',', quotechar='"')
    for row in csv_reader:
        print(row[0])


import json

with open("../data/songs.json") as json_file:
  data = json.load(json_file)

print(data)


import json

json_data = {
    "name": "Prins",
    "job": "Lecturer"
}

json_file = open("../data/output.json", "w")
json.dump(json_data, json_file, indent = 4)

json_file.close()

import requests

response = requests.get("https://miolajtech.github.io")
print(response.json())


import json
import requests

data = {
    "name": "Prins",
    "job": "Lecturer"
}

json_data = json.dumps(data)
requests.post("https://somesite.com/post", json=json_data)


import os
path = os.getcwd()
print(f"Current Working Directory: {path}")

for file in os.listdir(path):
  print(file)


with open("data.txt") as file:
  data = file.read()
  lines = data.split('\n')