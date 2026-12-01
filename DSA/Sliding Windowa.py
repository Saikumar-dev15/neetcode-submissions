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

print(sliding_window(arr, k))