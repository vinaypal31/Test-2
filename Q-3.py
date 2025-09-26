# 3.	Check if Two Strings are Anagrams
# Example: "listen" and "silent" → True


word1 = "listen"
word2 = "silent"

def anagrams(word1, word2):
    if len(word1) != len(word2):
        return "No, it is not an anagram"
    
    if sorted(word1) == sorted(word2):
        return "Yes, it is an anagram"
    else:
        return "No, it is not an anagram"

print(anagrams(word1, word2))