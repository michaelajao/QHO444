# Module tasks for week 4 "Guess the number"

import random as rnd

print("Please enter the minimum value: ")
min_value = int(input())
print("Please enter the maximum value: ")
max_value = int(input())

# The program should then generate and store a random number between the minimum and maximum value specified by the user.

random_num = rnd.randint(min_value, max_value)

print(f"I am thinking of a number between {min_value} and {max_value}.  Can you guess what it is?")

guess = int(input())

while guess != random_num:
    if guess < random_num:
        print("Your guess is too low.")
    else:
        print("Your guess is too high.")
    print("Try again: ")
    guess = int(input())
    
print(f"Congratulations! You guessed the number {random_num} correctly.")

