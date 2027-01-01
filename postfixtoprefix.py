
exp = input()
t = []

for i in exp:
    if i.isalnum():
        t.append(i)

    elif i in ["+", "-", "*", "/", "^"]:
        b = t.pop()
        a = t.pop()

        x = i + a + b
        t.append(x)

print(t.pop())
