#guess b /w 1 to 9
import random as r
guess = int(input('enter num:'))
ans = r.randint(1,9)
while guess != ans:
    if guess > ans:
        print('too high')
        guess = int(input('enter num:')) 
    elif guess < ans:
        print('too low')
        guess = int(input('enter num:'))

print('congrats you guessed it right')