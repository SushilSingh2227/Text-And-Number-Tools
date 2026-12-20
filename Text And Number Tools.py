def count_words(sentence):
    """Return the number of words in a sentence."""
    return len(sentence.split())


def find_longest_word(sentence):
    """Return the longest word, or an empty string if there are no words."""
    words = sentence.split()
    if not words:
        return ""
    return max(words, key=len)


def reverse_sentence(sentence):
    """Return the sentence with its characters in reverse order."""
    return sentence[::-1]


def is_prime(number):
    """Check whether a number is prime."""
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


def main():
    print("TEXT AND NUMBER TOOLS")
    print("--------------------")

    sentence = input("Enter a sentence: ")

    print("\nTEXT RESULTS")
    print(f"Word count: {count_words(sentence)}")

    longest = find_longest_word(sentence)
    print(f"Longest word: {longest if longest else '(no words entered)'}")
    print(f"Reversed sentence: {reverse_sentence(sentence)}")

    while True:
        try:
            number = int(input("\nEnter a whole number to check: "))
            break
        except ValueError:
            print("Please enter a valid whole number.")

    print("\nNUMBER RESULT")
    if is_prime(number):
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")


if __name__ == "__main__":
    main()
