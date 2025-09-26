# 2. Find the First Non-Repeating Character in a String
# Example: "aabbcdeff" → Output: "c"

word = "aabbcdeff"

count = {}

for i in word:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1

for i in word:
    if count[i] == 1:
     print(i) 
     break   ## break lagane se wo c ko print karke ruk jayega agar break hata denge to c, d, e bhi print ho jayenge 
            