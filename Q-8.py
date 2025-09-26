# 8. Merge Two Dictionaries Without Using Built-in update()
# Example: {"a":1,"b":2}, {"b":3,"c":4} → {"a":1,"b":3,"c":4}



dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

merged = {}

for i in dict1:
    merged[i] = dict1[i]

for i in dict2:
    merged[i] = dict2[i]

print(merged)
