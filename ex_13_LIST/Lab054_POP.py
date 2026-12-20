list1=[1,2,3,4,5]
#pop
list1.pop(4) # Remove and return item at index (default last)
print(list1) 

#clear
list1.clear() # clear all elements in list
print(list1) 

# # index(element, start, end)
# # Returns the index of the first occurrence of the element.
numbers = [10, 20, 30, 20, 40]
print(numbers.index(20))

#count- xount of same no
print(numbers.count(20))

#sort in ascending order
numbers.sort()
print(numbers)

#sort in descending order
numbers.sort(reverse=True)
print(numbers)

# max() / min() / sum() Works for numerical lists.
print(max(numbers))
print(min(numbers))
print(sum(numbers))

# Slicing (start, end-1) - index

print(numbers[1:4])

print("apple" in numbers)
print(20 in numbers)

l= list(range(1,5))
print(l)

# Nested Lists
matrix = [[1,2,3], [4,5,6], [7,8,9]]
print(matrix[1][2])

del numbers[0]
print(numbers)