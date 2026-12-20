for i in range(1,10,1):
    if i==5 or i==6:
        print(i)
    else:
        pass # do nothing skip it 


for number in range(10):
    if number % 2 == 0:
        continue
    else:
        print(number)