def find_perfect_sum():
    """
    Finds and prints all perfect numbers in a user-given range.

    A perfect number is one that equals the sum of all its proper divisors.
    For example, 6 = 1 + 2 + 3.

    Steps:
    1. Ask user for start and end numbers.
    2. Loop through each number in that range.
    3. For each number, find all divisors and add them.
    4. If divisor sum equals the number, it’s perfect.
    5. Keep a list of perfect numbers and total their sum.
    6. Show results at the end.
    """
    print("\n✨ Perfect Number Finder ✨")
    start_num = int(input("Enter the starting number: "))
    end_num = int(input("Enter the ending number: "))
    
    total_sum = 0
    perfect_numbers_found = []
    current_number = start_num

    while current_number <= end_num:
        if current_number > 1:
            divisor_sum = 0
            for i in range(1, current_number):
                if current_number % i == 0:
                    divisor_sum += i
            
            if divisor_sum == current_number:
                perfect_numbers_found.append(current_number)
                total_sum += current_number
        
        current_number += 1

    if perfect_numbers_found:
        print(f"Perfect numbers in range: {perfect_numbers_found}")
    else:
        print("No perfect numbers found in that range.")
    print(f"Sum of perfect numbers: {total_sum}\n")


def weight_magic():
    """
    Converts weight between kilograms and pounds.

    Steps:
    1. Ask user which conversion they want (K → P or P → K).
    2. Get the weight value.
    3. Multiply or divide using the conversion factor 2.20462.
    4. Display the converted result with two decimal places.
    """
    print("\n⚖️ Weight Converter ⚖️")
    print("K = convert kilograms → pounds")
    print("P = convert pounds → kilograms")
    user_choice = input("Choose (K/P): ").strip().upper()

    valid_choices = ["K", "P"]
    if user_choice not in valid_choices:
        print("Oops! Invalid choice.\n")
        return

    weight_value = float(input("Enter the weight value: "))
    conversion_factor = 2.20462

    if user_choice == "K":
        result = weight_value * conversion_factor
        print(f"{weight_value} kg = {result:.2f} lbs\n")
    else:
        result = weight_value / conversion_factor
        print(f"{weight_value} lbs = {result:.2f} kg\n")


def vowel_counter():
    """
    Counts vowels in a given string.

    Steps:
    1. Get a string from the user.
    2. Go through each character.
    3. Check if it’s one of the vowels (a, e, i, o, u, upper/lower case).
    4. Keep count and show the result.
    """
    print("\n🎶 Vowel Counter 🎶")
    user_text = input("Enter a sentence: ")
    vowel_chars = "aeiouAEIOU"
    vowel_count = 0

    for character in user_text:
        if character in vowel_chars:
            vowel_count += 1

    print(f"Number of vowels: {vowel_count}\n")


def average_range():
    """
    Calculates the average and range of a list of numbers.

    Steps:
    1. Ask how many numbers the user will enter.
    2. Collect all numbers into a list.
    3. Use sum() to find the total and divide by the length for average.
    4. Use max() and min() to find the range (max - min).
    5. Show both values formatted to 2 decimal places.
    """
    print("\n📊 Average & Range Calculator 📊")
    num_count = int(input("How many numbers will you enter? "))
    number_list = []

    for i in range(num_count):
        number = float(input(f"Enter number {i+1}: "))
        number_list.append(number)

    total = sum(number_list)
    average = total / len(number_list)
    range_value = max(number_list) - min(number_list)

    print(f"Average: {average:.2f}")
    print(f"Range: {range_value:.2f}\n")


def reverse_and_count():
    """
    Reverses a given string and counts how many words it has.

    Steps:
    1. Ask the user to type a sentence.
    2. Reverse the sentence using slicing [::-1].
    3. Split the sentence into words and count them.
    4. Print the reversed text and the word count.
    """
    print("\n🔁 Reverse & Word Count 🔁")
    input_text = input("Enter a sentence: ")
    reversed_string = input_text[::-1]
    words = input_text.split()
    word_count = len(words)

    print(f"Reversed: {reversed_string}")
    print(f"Word count: {word_count}\n")


def count_words_in_file():
    """
    Counts specific words ("is", "are", "has", "have") in a text file.

    Steps:
    1. Ask the user for a file name.
    2. Try to open and read the file safely.
    3. Convert the text to lowercase so counting is easier.
    4. For each target word, count how many times it appears.
    5. Show the results neatly.
    """
    print("\n📖 Word Counter 📖")
    file_name = input("Enter filename (e.g. story.txt): ")

    try:
        with open(file_name, "r") as file_handle:
            file_content = file_handle.read().lower()
    except FileNotFoundError:
        print("Could not open file. Make sure it exists!\n")
        return
    except:
        print("Something went wrong reading the file!\n")
        return

    target_words = ["is", "are", "has", "have"]
    print("\nWord counts:")
    for target_word in target_words:
        count = file_content.count(target_word)
        print(f"{target_word}: {count}")
    print()


def main_menu():
    """
    Main menu of the program.
    Shows the user all available functions and runs the one they pick.

    Keeps looping until the user chooses to exit (option 0).
    """
    program_running = True

    while program_running:
        print("🌟 CSF Assignment 1 - Part A 🌟")
        print("1. Find sum of perfect numbers")
        print("2. Convert weight units")
        print("3. Count vowels in a string")
        print("4. Find average and range")
        print("5. Reverse string & count words")
        print("6. Count specific words in a file")
        print("0. Exit")

        user_choice = input("Enter your choice: ")

        if user_choice == '1':
            find_perfect_sum()
        elif user_choice == '2':
            weight_magic()
        elif user_choice == '3':
            vowel_counter()
        elif user_choice == '4':
            average_range()
        elif user_choice == '5':
            reverse_and_count()
        elif user_choice == '6':
            count_words_in_file()
        elif user_choice == '0':
            print("\n👋 Goodbye! Have a great day!\n")
            program_running = False
        else:
            print("Invalid choice, try again!\n")


# Entry point of the program
if __name__ == "__main__":
    main_menu()
