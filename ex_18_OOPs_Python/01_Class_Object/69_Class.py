class Person:
    #Attributes/Properties
    name=None
    age=None
    gender=None
    address=None

    #Methods/Behaviours

    def talk(self):  # self - this , self will be first argument in every behaviour.
        print("Hi, I am talking")

    def sleep(self,name): # Arg with No Return
        print("I am a Method!!")
        print("Sleep", name)

    def sleep2(self,name): # Arg with Return
            print("I am a Method!!")
            print("Sleep", name)
            return None
    
def function_outside():
     print("Outside function")

geeta=Person()
amit=Person()
print(geeta.name)
geeta.sleep("pooja")
     