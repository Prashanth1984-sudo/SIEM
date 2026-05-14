import random
max_attempts=5
system_guess=random.randint(1,50)
print("welcome to number guessing game")
print("the rule is to be guess the number in between 1 to 50")
for user_guess in range(1,max_attempts+1):
     user_guess=int(input("Guess a number in between 1 to 50:"))
     if user_guess==system_guess:
          print("congratulations you've guessed the correct number")
          break
     elif user_guess<system_guess:
          print("too low,try again")
     else:
          print("too high,try again")
else:
     print("your attempts are ruined out and the system_guess is",system_guess)