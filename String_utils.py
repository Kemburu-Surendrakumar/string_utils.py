def reverse_string(text):
    return text[::-1]


def is_palindrome(text):
    # BUG 1: Does not handle uppercase/lowercase correctly
    return text == text[::-1]


def count_vowels(text):
    vowels = "aeiou"
    count = 0

    # BUG 2: Skips the last character
    for char in text.lower()[:-1]:
        if char in vowels:
            count += 1

    return count


def count_words(text):
    # BUG 3: Counts spaces instead of actual words
    return len(text) - len(text.replace(" ", ""))


def find_longest_word(text):
    # BUG 4: Returns the shortest word instead of longest
    words = text.split()

    if not words:
        return ""

    return min(words, key=len)


def remove_duplicates(text):
    # BUG 5: Removes all repeated characters, including first occurrences
    return "".join(char for char in text if text.count(char) == 1)
