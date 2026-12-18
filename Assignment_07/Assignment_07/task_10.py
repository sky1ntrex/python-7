n = int(input())
scores = {}
for i in range(n):
    subject, score = input().split()
    scores[subject] = int(score)
print(scores)
print(max(scores, key=scores.get))
