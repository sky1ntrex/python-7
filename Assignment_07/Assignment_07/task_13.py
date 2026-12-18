import sys

scores = {}
for line in sys.stdin:
    if not line.strip():
        break
    name, score = line.split()
    scores[name] = int(score)

print(scores)
for name, score in scores.items():
    if score >= 60:
        print(name + ": Pass")
    else:
        print(name + ": Fail")
