# 6. Count Character Frequencies in a String (Using dict / Counter)
# Input: "programming" → { 'p':1, 'r':2, 'o':1, 'g':2, 'a':1, 'm':2, 'i':1, 'n':1 }


word="programming"

count_char={}
for i in word:
    if i in count_char:
        count_char[i]=count_char[i]+1
    else:
        count_char[i]=1
print(count_char)
