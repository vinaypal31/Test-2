#  1.	Reverse a String Without Using [::-1] or Built-in Functions
# Note: Write a function to reverse a string manually (using loops or recursion)

def rev_word(str):
    word = " "
    for i in str:
        word = i + word

    return word

print(rev_word("vinay"))

