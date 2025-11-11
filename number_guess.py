import random
secret_guess=random.randint(1,100)
guess=0
while (guess<3):
    user_guess=int(input("enter a number:"))
    if (user_guess<secret_guess):
         print("Too low....Try again!")
    elif (user_guess>secret_guess):
         print("Too high....Try again!")
    else:
         print("Correct! the number was ",secret_guess)
         break
    guess+=1
if (user_guess!=secret_guess):
    print("Oops! Out of attemps........Better Luck Next Time! The secret number was",secret_guess)
