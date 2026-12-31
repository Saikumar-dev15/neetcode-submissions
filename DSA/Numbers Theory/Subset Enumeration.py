a = [10, 20, 30]
n = len(a)

for mask in range(1<<n):
    subset = []
    
    for i in range(n):
        if mask & (1<<i):
            subset.append(a[i])
            
    print(subset)
    
    

from itertools import permutations

a = [1,2,3]

for p in permutations(a,3):
    print(p)



#Problem: Apple Division.
#You have n apples, each with a certain weight.
#You need to divide the apples into two groups such that the difference between their total weights is minimum.

x = [3,2,7,4,1]
n = len(x)
total = sum(x)

ans = float('inf')

for apples in range(1<<n):
    s = 0
    for i in range(n):
        if apples & (1<<i):
            s += x[i]
    diff = abs(total - 2*s)
    ans = min(ans, diff)
    
    print(ans)