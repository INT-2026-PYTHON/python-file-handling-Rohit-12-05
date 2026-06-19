"""
## 3. Words Containing All Five Vowels  *(Medium)*

=================================================
WORDS WITH ALL VOWELS
=================================================

Problem Statement:
Read the text file `sowpods.txt` and PRINT
every word that contains ALL FIVE vowels
('a', 'e', 'i', 'o', 'u') at least once.
The order of the vowels does NOT matter, and
the check should be case-insensitive.


-------------------------------------------------
Input Example (sowpods.txt sample):
education
sequoia
facetious
hello
audio
unequivocal

Output Example:
education
sequoia
facetious
unequivocal
Total words with all vowels: 4

-------------------------------------------------
Explanation:
- "education" contains a, e, i, o, u -> yes
- "sequoia"   contains a, e, i, o, u -> yes
- "facetious" contains a, e, i, o, u -> yes
- "hello"     missing a, i, o, u     -> no
- "audio"     missing e               -> no
- "unequivocal" contains a,e,i,o,u   -> yes
=================================================

"""

def words_with_all_vowels(filepath):
    vowels = set('aeiou')
    count = 0

    with open(filepath, 'r') as file:
        for line in file:
            word = line.strip().lower()
            
            # If the set of vowels is a subset of the letters in the word
            if vowels.issubset(set(word)):
                print(word)
                count += 1
                
    print(f"Total words with all vowels: {count}")

# Run the function
if __name__ == "__main__":
    words_with_all_vowels('sowpods.txt')