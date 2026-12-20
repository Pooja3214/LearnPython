my_set={1,2,3}
print(my_set)

# # SET
# # Collection of Unique
# # {} - parenthesis

# list_of_unique_items = {1, 2, 3, 4, 4, 5, 5}
# print(list_of_unique_items)

list1= [34,10,20,10,40]
set1= set(list1)
print(set1)

empty= set()
print(type(empty))

mixed={23,1,6,74}
mixed.add(50)
print(mixed)


a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)
print(a.union(b))

print(a & b)
print(a.intersection(b))

print(a-b)
print(a.difference(b))