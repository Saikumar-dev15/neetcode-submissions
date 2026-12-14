mod = 100*9+ 7

a= 200
b = 300

add = (a+b) % mod
mul = (a*b) % mod

print(add)
print(mul)

#Modular Exponential.

def modexp(a,b,mod):
    ans =1
    while b > 0:
        if b%2 ==1:
            ans = (ans*a)%mod
        
        a = (a*a) % mod
        b //=2
        
    return ans

print(modexp(2, 10, 10**9+7))