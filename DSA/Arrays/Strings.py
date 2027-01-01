s = "banana"


for ch in "abcdefghijklmnopqrstuvwxyz":
    count = s.count(ch)
    
    if count > 0:
        print(count)
        

#Using dictionaries

s = "banana"
freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    
    else:
        freq[ch] = 1
print(freq)


a = "education"

for ch in a:
    if ch in "aeiou":
        count += 1
print(count)
    