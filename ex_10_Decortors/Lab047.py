import time

def print_logs(func):
    def wrapper():
        print("Start the logs")
        func()
        print("End of the log")
    return wrapper

def time_decorator(func):
    def wrapper():
        start_time= time.time()
        print(start_time)
        func()
        end_time= time.time()
        print(end_time)
        print("Total Time Take by Func -> ", end_time - start_time)
    return wrapper

@print_logs
@time_decorator
def test1():
    print("Add a function, time taken by this function 1")
    time.sleep(2)

test1()