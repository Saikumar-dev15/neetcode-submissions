def sliding_window(arr, k):             #Fixed Sliding Window...
    window_val = 0
    max_val =0 
    
    for i in range(k):
        window_val += arr[i]
    
    max_val = window_val
    
    for i in range(k, len(arr)):
        window_val = window_val - arr[i-k]
        window_val = window_val + arr[i]
        
        max_val = max(max_val , window_val)
        
    return max_val

arr = [2, 1, 5, 1, 3, 2]
k=3

#print(sliding_window(arr, k))


# Variable Sliding windows

def min_subarray(arr, target):
    left = 0
    window_sum = 0
    min_sum = float('inf')
    
    for right in range (len(arr)):
        window_sum += arr[right]
        
        while window_sum >= target:
            min_sum = min(min_sum , right-left+1)
            window_sum -= arr[left]
            left += 1
            
    if min_sum == float('inf'):
        return 0 
    
    return min_sum

arr = [2,3,1,2,4,3]
target = 7

print(min_subarray(arr, target))