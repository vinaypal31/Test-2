# 7. Find Duplicate Elements in a List Using Dictionary
# Input: [1,2,3,2,4,5,1,6] → Duplicates: [1,2]


list = [1,2,3,2,4,5,1,6]
count = []
duplicate = []

for i in list:
    if i in count:
        duplicate.append(i)
    else:
        count.append(i)

print(duplicate)        