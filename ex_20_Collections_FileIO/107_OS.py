import os

print(os.getcwd())
full_path=os.path.join(os.getcwd(), "ex_20_Collections_FileIO/p.txt")
print(full_path)

file=open(full_path,'r')
print(file.read())