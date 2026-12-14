def gcd(a,b):
    while b != 0:
        a,b = b , a%b

    return a

print(gcd(24,36))


#gcd of an array


import math
a = [12, 24, 36, 48]

ans = a[0]

for i in range(1, len(a)):
    ans = math.gcd(ans, a[0])
    
print(ans)