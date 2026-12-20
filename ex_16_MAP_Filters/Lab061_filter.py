nums=[1,2,3,4,5,6]

def even_num(x):
   return x%2==0

# filter- print the filter elemnts only
print(list(filter(even_num, nums)))

test_results = ["PASS", "FAIL", "PASS", "SKIP", "FAIL"]
pass_give= list(filter(lambda x:x=="PASS", test_results))
print(pass_give)
