class Car:
    def __init__(self):
        self.public_p="ppoja"
        self._protected_baby="pass123"
        self.__private_baby="pass123"

    def nany(self):
        self.__password_yogesh_private = "345"

d=Car()
print(d.public_p)
print(d._protected_baby)

d.nany()
# d.__password_yogesh_private   - Not allowed ecap
