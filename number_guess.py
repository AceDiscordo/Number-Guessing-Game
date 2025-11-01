import random

def number_guessing_game():
    while True:
        number_to_guess = random.randint(1, 100)
        player_guess = int(input("Guest a number between 1 to 100: "))
        while True:
            if player_guess < number_to_guess:
                player_guess = int(input("Too low! Try again: "))
            elif player_guess > number_to_guess:
                player_guess = int(input("Too high! Try again: "))
            else:
                print("Congratulations! You've guessed the correct number.")
                break
        quit = input("Enter n to exit, or any other key to play again: ")
        if quit.lower() == 'n':
            break

if __name__ == "__main__":
    number_guessing_game()