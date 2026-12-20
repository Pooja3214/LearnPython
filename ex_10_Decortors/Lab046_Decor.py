def before_after_ui_test(func):
    def wrapper():
        print("Before the TC executed")
        func()
        print("After the TC done")

    return wrapper

@before_after_ui_test
def test_ui():
    print("Hi, I am testing UI")

test_ui()