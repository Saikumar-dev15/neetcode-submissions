#lower bounds

def lower_bound(arr, target):
    low = 0
    high = len(arr)
    
    while low < high:
        mid = (low+high)//2
        
        if arr[mid] < target:
            low = mid +1
            
        else:
            high = mid

    return low

arr= [10,11,11,11,12,12,13,14]
target = 12
print(lower_bound(arr, target))


#upper bounds

def upper_bound(arr, target):
    low = 0
    high = len(arr)
    
    while low < high :
        mid = (low+high)//2
        
        if arr[mid] <= target :
            low = mid +1
            
        else:
            high = mid
    return low

arr = [10,11,13,13,13,14,15,16]
target = 13
print(upper_bound(arr, target))