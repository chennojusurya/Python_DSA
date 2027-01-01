
exp = input()
t = []

for i in exp[::-1]:
    if i.isalnum():
        t.append(i)

    elif i in ["+", "-", "*", "/", "^"]:
        a = t.pop()
        b = t.pop()

        x = "(" + a + i + b + ")"
        t.append(x)

print(t.pop())
