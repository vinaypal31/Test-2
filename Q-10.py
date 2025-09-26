# 10. Move all 0's at last without changing the order.    
# Input: [0, 3, 12, 0, 4, 9, 0] → Duplicates: [3, 12, 4, 9, 0, 0, 0]


list= [0, 3, 12, 0, 4, 9, 0]
order = []
for i in list:
    if i ==0:
        list.remove(i)
        list.append(i)
print(list)