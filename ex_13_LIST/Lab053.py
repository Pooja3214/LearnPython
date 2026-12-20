my_list = [1, 2, 3]
my_list[0]="Pooja"

print(my_list)
 # It will overwrite because a list is mutable. 

 # Indexing
print("element at index 1:", my_list[1])

# append() - # Append object to the end of the list.
my_list.append(4)
print(my_list)

# extend() - Append a new list
my_list.extend([5,6,7,8,9])
print(my_list)

# insert()
my_list.insert(0,11)
print(my_list)

#remove
my_list.remove(11)
print(my_list)

#copy
copy_list=my_list.copy()
print(copy_list)