pb_global_b =12

def my_function():
    p_a=5
    print(p_a)
    print(pb_global_b)

print(pb_global_b)
#print(p_a)  Local variable not accessible outside function
my_function()

public_toilet = "PB"

def home():
    private_toilet = "PT"
    print(public_toilet) #PB
    print(private_toilet) #PT

def stranger():
    print(public_toilet) 
    # print(private_toilet)