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
