class MathClass:
    def add(self,a,b):
        return a+b

    def add(self,a,b,c=10):
        return a+b+c

ob_ref= MathClass()
print(ob_ref.add(2,3))
print(ob_ref.add(2.12,3.15))