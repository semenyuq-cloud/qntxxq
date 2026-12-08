prices = {'apple': 120, 'banana': 80, 'milk': 150, 'bread': 65, 'cheese': 320, 'tea': 190}
s = 0
for k in prices:
    print(k + ':', prices[k])
    s = s + prices[k]
print(s)

