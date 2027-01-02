def binary_search(arr, target):
    low = 0
    high = len(arr)-1
    
    while low <= high :
        mid = (low+high)//2
        
        if arr[mid] == target:
            return mid
        
        elif arr[mid] <= target:
            low = mid + 1
            
        else :
            high = mid -1
            
    return -1

arr = [10,11,12,13,14,15,16]
target = 15
print(binary_search(arr, target))