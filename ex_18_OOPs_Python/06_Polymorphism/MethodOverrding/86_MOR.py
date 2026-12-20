class BaseTest:
    def run(self):
        print("I am running Base test")

class LoginTest(BaseTest):
    def run(self):
        print("I am running Login Test")

# t = BaseTest()
t=LoginTest()
t.run()