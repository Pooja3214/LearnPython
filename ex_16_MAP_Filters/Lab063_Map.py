numbers = [1, 2, 3, 4, 5]

def square(x):
    return x**2

#map- compares all the elemnts and return all
all_number= list(map(square,numbers))
print(all_number)

name = ["priya", "munish", "qa", "lucky"]

def upper_case(x):
    return x.upper()

upperCase_names=list(map(upper_case,name))
print(upperCase_names)

response_times_ms = [1200, 1500, 1800]

response_times=list(map(lambda x: x/1000, response_times_ms))
print(response_times)