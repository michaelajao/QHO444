# # def get_name():
# #   print("Please enter your name")
# #   name = input()
# #   return name
  
# # print("Retrieved name:", get_name())


# def sum_weight(w_char, w_inv):
#     total_weight = w_char + w_inv
#     return total_weight


# def calc_avg_weight(w_char, w_inv):
#     total_weight = sum_weight(w_char, w_inv)
#     average_weight = total_weight / 2
#     return average_weight

# def run():
#     print("What is the weight of the person?")
#     w_char = int(input())
    
#     print("What is the weight of their inventory?")
#     w_inv = int(input())
    
#     user_prompt = input("What would you like to calculate (sum or average)?")
    
#     if user_prompt == "sum":
#         print(f"The sum of the weights is: {sum_weight(w_char, w_inv)}")
#     elif user_prompt == "average":
#         result = calc_avg_weight(w_char, w_inv)
#         print(f"The average of the weights is: {result}")
        
        

# run()



# import random as rnd
# import numpy as np
# import pandas as pd
# from random import randint



# number = rnd.randint(1, 100)

# data = pd.read_csv("data.csv")


import random as rnd

print(rnd.randrange(1, 10, 1))