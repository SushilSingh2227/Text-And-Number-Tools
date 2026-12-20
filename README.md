# Text and Number Tools

## What it does
This Python program asks the user for a sentence and a whole number. It then:
- Counts the words in the sentence.
- Finds the longest word.
- Reverses the sentence character by character.
- Checks whether the number is prime.

## Functions
Each task has its own function: `count_words()`, `find_longest_word()`,
`reverse_sentence()`, and `is_prime()`. The `main()` function handles input
and prints the labelled results.

## Decisions
- Words are separated using whitespace (`split()`), so multiple spaces do not
  affect the word count.
- If two or more words share the maximum length, the first one is displayed.
- The sentence is reversed character by character, including spaces and
  punctuation.
- Numbers below 2 are not prime. Invalid number input is requested again.

## How to run
Save `text_number_tools.py`, open a terminal in its folder, and run:

```bash
python text_number_tools.py
```
