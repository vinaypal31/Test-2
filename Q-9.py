# 9. From a list Find Second Largest Number.

list=[10, 30, 40, 50 , 60 , 90]
first_max = 0
second_max = 0
for i in list:
    if i > first_max:
        second_max = first_max
        first_max=i
    elif i > second_max and i < first_max:
        second_max
        
print(second_max)