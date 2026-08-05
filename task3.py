import random
random_number = random.randint(1, 100)
another_round = True
attempts = 6
points=0
while another_round:
    if attempts > 0:
        guess = int(input(f"you have {attempts} attempts to guess a number between 1 and 100: "))
        if guess > random_number:
            if guess - random_number >= 10:
                print("Too high! Try again.")
            elif guess - random_number < 10:
                print("Close! Try again.")
        elif guess < random_number:
            if random_number - guess >= 10:
                print("Too low! Try again.")
            elif random_number - guess < 10:
                print("Close! Try again.")
        else:
            print("Congratulations! You guessed the correct number.")
            print("guess remaining:", attempts)
            print("points earned:", attempts)
            print("Total points:", points + attempts)
            play_again = input("Do you want to play again? (yes/no): ").strip().lower()
            if play_again == "yes":
                random_number = random.randint(1, 100)
                another_round = True
                attempts = 7
            elif play_again == "no":
                another_round = False
    else:
         print(f"Sorry, you've run out of attempts. The correct number was {random_number}")
         play_again = input("Do you want to play again? (yes/no): ").strip().lower()
         if play_again == "yes":
            random_number = random.randint(1, 100)
            another_round = True
            attempts = 7
         elif play_again == "no":
            another_round = False      
    attempts -= 1

