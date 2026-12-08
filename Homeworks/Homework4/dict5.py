text = 'abracadabra!'
d = {}
for c in text:
    if c != ' ':
        if c in d:
            d[c] = d[c] + 1
        else:
            d[c] = 1
print(d)

