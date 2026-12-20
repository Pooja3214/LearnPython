class MathOperation:

    def div(self, a,b):
        return a/b

    @staticmethod
    def sum(a,b):
        return a+b

print(MathOperation.sum(4,5))

t=MathOperation()
print(t.div(4,2))

        
        