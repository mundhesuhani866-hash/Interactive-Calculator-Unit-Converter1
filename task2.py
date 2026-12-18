
import random
import string


def number_guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0
    score = 100

    print("I have selected a number between 1 and 100.")
    print("Try to guess the correct number!")

    while True:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try a higher number.")
            elif guess > secret_number:
                print("Too high! Try a lower number.")
            else:
                score = max(10, 100 - (attempts - 1) * 10)
                print("\nCongratulations! You guessed the correct number.")
                print("Correct number:", secret_number)
                print("Total attempts:", attempts)
                print("Your score:", score)
                break

        except ValueError:
            print("Invalid input! Please enter a whole number.")


def word_counter():
    print("\n===== WORD COUNTER =====")

    filename = input("Enter text file name (default: sample.txt): ").strip()

    if filename == "":
        filename = "sample.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = text.lower().split()
        cleaned_words = []

        for word in words:
            word = word.strip(string.punctuation)
            if word:
                cleaned_words.append(word)

        total_words = len(cleaned_words)
        frequency = {}

        for word in cleaned_words:
            frequency[word] = frequency.get(word, 0) + 1

        print("\nTotal words:", total_words)
        print("\nWord Frequency:")

        for word, count in sorted(frequency.items()):
            print(word, ":", count)

    except FileNotFoundError:
        print("Error! File not found. Please check the file name.")

    except OSError:
        print("Unable to read the file.")


def main():
    while True:
        print("\n===== PROJECT 02 =====")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


main()
