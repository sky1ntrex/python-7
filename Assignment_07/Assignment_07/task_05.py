def count_letters(word):
    counts = {}
    for char in word:
        counts[char] = counts.get(char, 0) + 1
    return counts


first, second = input().split()
if count_letters(first) == count_letters(second):
    print("Anagram")
else:
    print("Not an anagram")
