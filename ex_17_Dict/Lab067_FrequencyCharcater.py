# Frequency of Characters in a String
# Write a program to count the frequency
# of each character in a given string.

word="automation"

char_count={}
for c in word:
    char_count[c]=char_count.get(c,0)+1
   
print(char_count)