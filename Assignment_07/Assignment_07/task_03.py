text = input()
counts = {}
for char in text:

    counts[char] = counts.get(char, 0) + 1

best = ""
record = 0
for char, count in counts.items():
    if count > record:
        record = count
        best = char
print(best)
