#Dictionary (dict) is a built-in data type that stores data in key-value pairs.
my_dict={
    "name":"Pooja",
    "age": 34,
    "role": "SDET",
    "exp": 3
}

print(my_dict)
print(my_dict["age"])

my_dict["role"]="QA"
print(my_dict)

del my_dict["age"]
print(my_dict)

for key,value in my_dict.items():
    print(key,value)

print("age" in my_dict)
print("role" in my_dict)