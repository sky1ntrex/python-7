from ast import literal_eval

line = input()
end = line.index("}") + 1
first = literal_eval(line[:end])
rest = line[end:].strip()
if not rest:
    rest = input()
second = literal_eval(rest)
first.update(second)
print(first)
