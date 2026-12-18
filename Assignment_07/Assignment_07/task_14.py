n = int(input())
data = {}
for i in range(n):
    key, space, value = input().strip().partition(" ")
    value = value.strip()
    if value.upper() == "NONE":
        value = None
    data[key] = value
print(data)

for key in list(data):
    if data[key] is None or data[key] == "":
        del data[key]
print(data)
