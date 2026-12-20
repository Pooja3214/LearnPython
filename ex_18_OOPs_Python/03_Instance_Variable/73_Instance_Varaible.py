a=12 #Global

class Person:
    b=11 #Instance, Class , Attribute...property

    def print_info(self):
        l=3
        print(self.b)

    def talk(self):
        print(self.b)
        print(a)

c=Person()
c.talk()
c.print_info()