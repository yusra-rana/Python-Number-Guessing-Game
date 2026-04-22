import random 
print("Hi!welcome to the number guessing game.\nYou have 7 chances to guess the number.Lets'start!")
low = int(input("Enter the Lower Bound "))
high =int(input("Enter the Upper Bound:"))
print( f"\n You have 7 chances to guess the number between{low} and {high}. let's start !")
num = random.randint(low,high)
ch = 7
gc = 0
while gc < ch :
    gc +=1
    guess = int (input('Enter your guess:'))
    if guess == num:
        print(f'correct! the number is {num}. you guessed is it in {gc} attempts.')
        break
    elif gc >= ch and guess!= num:
       print(f'Sorry! The number was {num}. Better luck next time.')

    elif guess> num:
        print('To high! Try a lower number.')
    elif guess < num:
        print('Too low! Try a higher number.')
        
