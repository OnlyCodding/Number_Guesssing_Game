#Word Guessing Game

import random
random_number = random.randint(1,100) #1 ve 100 arasında rastgele bir sayı gönder.
remaining_attempts = 5
score = 100 #başlangıç puanı
attempt_count = 0 #deneme sayısı
print("Guess a number between 1 and 100")
print(f"Your starting score:{score}")

while remaining_attempts>0:
    guess = int(input("Your guess:"))
    attempt_count+=1
    if(guess<1 or guess>100):
        print("Please enter a number between 1 or one hundred!")
        continue
    if(guess==random_number):
        print(f"Congratulations! You guessed the number correctly on your {attempt_count}.attempt.")
        print(f"Your total score: {score}")
        break

    elif(guess<random_number):
        print("Try a larger number.")
        remaining_attempts -= 1
        score-=15
    else:
        print("Try a smaller number.")
        remaining_attempts -= 1
        score-=15
    
    if(remaining_attempts > 0):
        print(f"Remaining attempts: {remaining_attempts}")
        print(f"Your current score:{score}")

    else:
        print("Unfortunately, you ran out of attempts!")
        print("Your total score is:",score)
        


       

        








