"""
## 6. Words in sonnet_words.txt but NOT in sowpods.txt  *(Hard)*

=================================================
WORDS UNIQUE TO THE SONNET
=================================================

Problem Statement:
Read the text files `sowpods.txt` and
`sonnet_words.txt`. PRINT every word that
appears in `sonnet_words.txt` but does NOT
appear in `sowpods.txt`.

This problem is about CHOOSING THE RIGHT DATA
STRUCTURE. If you check each sonnet word
against the SOWPODS list with a nested loop,
the work is O(N*M). Using SETS turns the
membership check into O(1), giving you an
overall O(N + M) algorithm.

-------------------------------------------------
Input Example:
sowpods.txt sample:
   thee
   love
   summer
   day
   eyes
   shall
   more

sonnet_words.txt sample:
   shall
   i
   compare
   thee
   to
   a
   summer
   day

Output Example:
Words in sonnet but not in sowpods:
['a', 'compare', 'i', 'to']
Total: 4

-------------------------------------------------
Explanation:
sonnet words -> {'shall', 'i', 'compare',
                 'thee', 'to', 'a', 'summer',
                 'day'}
sowpods set   -> {'thee', 'love', 'summer',
                  'day', 'eyes', 'shall',
                  'more'}
Difference (sonnet - sowpods)
              -> {'i', 'compare', 'to', 'a'}
After sorting -> ['a', 'compare', 'i', 'to'].
=================================================

"""

def unique_sonnet_words(sonnet_file, sowpods_file):
    # 1. Read SOWPODS into a Set
    with open(sowpods_file, 'r') as f:
        # We use a set comprehension to strip newlines and load the set directly
        sowpods_set = {line.strip().lower() for line in f}

    # 2. Read Sonnet into a Set
    with open(sonnet_file, 'r') as f:
        sonnet_set = {line.strip().lower() for line in f}

    # 3. Find words in sonnet but NOT in sowpods
    unique_words = sonnet_set - sowpods_set
    
    # 4. Sort and print
    sorted_uniques = sorted(list(unique_words))
    
    print("Words in sonnet but not in sowpods:")
    print(sorted_uniques)
    print(f"Total: {len(sorted_uniques)}")

# Run the function
if __name__ == "__main__":
    unique_sonnet_words('sonnet_words.txt', 'sowpods.txt')
    