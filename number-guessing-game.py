import random

# Creating a helper function to compare user's number and random number
def compare_nums(user_num, rand_num):
    if user_num == rand_num:
        return f"You win! {user_num} was the correct number :)"
    elif user_num > rand_num:
        return f"{user_num} is too high to the number I'm thinking of."
    else:
        return f"{user_num} is too low to the number I'm thinking of."

# Creating the function for the game
def num_guess_game():
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number from 1 to 100.")

    # Generating random number from 1-100
    random_num = random.randint(1, 101)

    while True:
        # Asking user for a whole number
        try:
            user_number = int(input("Enter a whole number from 1 to 100:  "))
        except ValueError:
            print("You did not enter a whole numer.")

        # Using the compare helper function t compare both numbers
        print(compare_nums(user_number, random_num))

        if user_number == random_num:
            break
        else:
            print("Try agin.")
    print("Goodbye")
    return

num_guess_game()





