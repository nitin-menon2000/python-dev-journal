#!/usr/bin/env python3
"""Count vowels in a text."""


def count_vowels(text):
    # simple vowel check
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


def main():
    # example sentence
    text = "Learning Python step by step"
    print("Text:", text)
    print("Vowels:", count_vowels(text))


if __name__ == "__main__":
    main()
