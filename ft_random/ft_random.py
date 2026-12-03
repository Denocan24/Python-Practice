import random


def number_guessing_game():
    """Guess the secret number within a limited number of attempts."""
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 20)  # random integer between 1 and 20 (both included)
    attempts_left = 5

    while attempts_left > 0:
        try:
            guess = int(input(f"Guess a number between 1 and 20 ({attempts_left} attempts left): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess == secret_number:
            print("Congratulations, you guessed it!")
            return
        elif guess < secret_number:
            print("Try a higher number.")
        else:
            print("Try a lower number.")
        attempts_left -= 1

    print(f"You are out of attempts. The number was {secret_number}.")


def roll_dice():
    """Roll a chosen number of six-sided dice and show the total."""
    print("\n--- Dice Roll ---")
    dice_count = int(input("How many dice do you want to roll? "))
    rolls = [random.randint(1, 6) for _ in range(dice_count)]
    print("Rolls:", rolls)
    print("Total:", sum(rolls))


def random_choice_demo():
    """Pick random items from a list."""
    print("\n--- Random Choice ---")
    fruits = ["apple", "pear", "banana", "strawberry", "cherry"]
    print("List:", fruits)
    print("Random pick:", random.choice(fruits))  # one random item
    print("3 unique picks:", random.sample(fruits, 3))  # no repeated items


def shuffle_list_demo():
    """Shuffle a list in place."""
    print("\n--- Shuffle a List ---")
    numbers = list(range(1, 11))
    print("Before:", numbers)
    random.shuffle(numbers)  # changes the original list
    print("After:", numbers)


def generate_password():
    """Generate a random password of the requested length."""
    print("\n--- Random Password ---")
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!?#"
    length = int(input("Password length: "))
    password = "".join(random.choice(characters) for _ in range(length))
    print("Your password:", password)


def main_menu():
    """Show the menu and run the selected exercise until the user exits."""
    while True:
        print("\n===== RANDOM EXERCISE =====")
        print("1) Number guessing game")
        print("2) Roll dice")
        print("3) Random choice")
        print("4) Shuffle a list")
        print("5) Generate a password")
        print("0) Exit")

        choice = input("Your choice: ")

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            roll_dice()
        elif choice == "3":
            random_choice_demo()
        elif choice == "4":
            shuffle_list_demo()
        elif choice == "5":
            generate_password()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()