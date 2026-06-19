"""
## 5. Longest Palindrome in the File  *(Hard)*

=================================================
LONGEST PALINDROME
=================================================

Problem Statement:
Read the text file `sowpods.txt` and find the
LONGEST PALINDROME word in the file.

If multiple palindromes share the maximum
length, print ALL of them.

-------------------------------------------------
Input Example (sowpods.txt sample):
level
radar
noon
civic
deified
racecar
rotator
malayalam

Output Example:
Longest palindrome length: 9
malayalam

-------------------------------------------------
Explanation:
Lengths of the palindromes in the sample:
   level    -> 5
   radar    -> 5
   noon     -> 4
   civic    -> 5
   deified  -> 7
   racecar  -> 7
   rotator  -> 7
   malayalam -> 9
The longest is "malayalam" with 9 characters.
=================================================

"""

def is_palindrome(word):
    return word == word[::-1]

def longest_palindrome(filepath):
    max_length = 0
    longest_words = []

    with open(filepath, 'r') as file:
        for line in file:
            word = line.strip().lower()
            
            if is_palindrome(word):
                current_length = len(word)
                
                # If we found a NEW longest word, reset the list and update the max
                if current_length > max_length:
                    max_length = current_length
                    longest_words = [word]
                # If we found a tie, add it to the existing list
                elif current_length == max_length:
                    longest_words.append(word)

    print(f"Longest palindrome length: {max_length}")
    for word in longest_words:
        print(word)

# Run the function
if __name__ == "__main__":
    longest_palindrome('sowpods.txt')
    