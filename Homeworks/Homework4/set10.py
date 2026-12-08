nums = [2, 7, 11, 15, -2, 8, 4, 6]
target = 9
s = set(nums)
res = set()
for a in nums:
    b = target - a
    if b in s:
        if a <= b:
            res.add((a, b))
print(res)

