input_string = "hello, world!"
vowels="aeiou"
vowel_count=0
result=list()

for c in input_string:
    if c in vowels:
        vowel_count=vowel_count+1
    result.append(c)

print(vowel_count)
print(result)