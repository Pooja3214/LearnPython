a=8

class Counter:
    count=0

    def __init__(self,name):
        self.name=name
        self._name_protected=name
        self.__name_private=name

    @classmethod
    def total(cls):
        return cls.count

    @staticmethod
    def is_valid(name):
        return bool(name.strip())

c= Counter(100)
print(c.total())

print(Counter.is_valid("Ppp"))
