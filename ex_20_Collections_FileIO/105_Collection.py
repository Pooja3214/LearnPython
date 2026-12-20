from collections import *
# list -> coCollection of items
# tuple -> list but can't modified
# set ->  no duplicates
# dict -> key and value pair

# ++ version of the in built, better version of the inbuilt
# t=tuple(34,True,"Pet")



info= namedtuple("info",["name", "age", "address"])
t=info('pooja', 21, "pune")
print(t)

# count elements from a string
c=Counter('ahjjakjjkkcjjjcc')
print(c)
print(c.most_common(3))
print(c.total())

# defaultdict is a dictionary subclass from Python's built-in collections module 
# that automatically assigns a default value to a missing key instead of raising a KeyError.

from collections import defaultdict
groups=defaultdict(list)
for w in ["apple", "avocado", "banana"]:
    groups[w[0]].append(w)

counts= defaultdict(int) #missing 0
uniques=defaultdict(set) #missing set()
nested=defaultdict(lambda: defaultdict(int))
print(counts)
print(uniques)