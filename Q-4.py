# 4.  Find Missing Number in an Array (1 to N)
# Array: [1, 2, 4, 5, 6] → Missing: 3


arr = [1, 2, 4, 5, 6]

for i in range(1, len(arr)): 
    if i not in arr:
        print("Missing :", i)
        
