nums = [45, 12, 89, 34, 89, 67, 23]
m1 = max(nums)
m2 = 0
for n in nums:
    if n < m1 and n > m2:
        m2 = n
print(m2)

