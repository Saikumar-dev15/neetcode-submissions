#Prime Numbers.
def is_prime(n):
    if n<=1:
        return False
    
    for i in range (2, int(n**0.5)+1):
        if n%i == 0:
            return False
    return True

n = 17
#if is_prime(n):
#    print("It is a Prime")
    
#else:
#    print("It is not a prime")
    
    
#Sieve Eratosthenes

def Sieve(n):
    is_prime = [True]*(n+1)
    
    is_prime[0] = False
    is_prime[1] = False

    for i in range(2, int(n**0.5)+1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                    is_prime[j] =False

    prime = []
    for i in range(2, n+1):
        if is_prime[i]:
            prime.append(i)
    return prime

print(Sieve(20))