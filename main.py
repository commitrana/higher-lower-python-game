#import random
import random
from game_data import data
from art import logo
from art import vs
#set the count to 0
count = 0
game_on = True

#set a variable as Ans
print(logo)


#include a loop
while game_on:

      A = random.choice(data)
      B = random.choice(data)
      while A == B:
          B = random.choice(data)
      Compare_A = f"{A['name']},{A['description']},From {A['country']}"
      print(f"Compare A = {Compare_A}")

      print(vs)

      Compare_B = f"{B['name']}, {B['description']},From {B['country']}"
      print(f"Against B = {Compare_B}")

      print("Who has more followers ?")
      Ans = input("Type 'A' or 'B' ").upper()

      if A['follower_count'] > B['follower_count']:
        correct_answer = "A"
      else:
        correct_answer = "B"


      if Ans == correct_answer:
        count += 1
        print(f"Correct ! Current score: {count}")
      else:
        print(f"Wrong! Final score: {count}")
        again = input("Wanna try again: 'YES' or 'NO' ?").upper()
        if again == "YES":
              print("\n"*20)
              print(logo)
              count = 0
              game_on = True
        else:
              game_on = False

