import os
filePath= os.path.join(os.getcwd(),"ex_20_Collections_FileIO/testdata.txt")

file=open(filePath,'r')
print(file.read())