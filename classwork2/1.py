def is_prime(n , d = 2):
     if d * d > n:
         return True
     if n % d == 0:
         return False
     return is_prime(n , d + 1)

n = int(input("Ввод"))
if is_prime(n):
    print("Yes")
else:
    print("No")
