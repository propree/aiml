print("its funandmodules.py")
#python supporrs positional onnly and keyword only parameters

def create_user(name,age,role="user"):
    print(name,age,role)
    
#postional only parameters :- its like cpp and java
create_user("preetesh",1,role="admin") #this is valid 
#create_user("admin","preetesh",1) # this one is invalid #


#keyword only parameters :- its like python's * syntax you can send it in any order 
create_user(role="admin",name="preetesh",age=1);
# here in python mathced arguments using parameter names rather than postinos


def create_pree(name,age,/):
    print(name,age)
    
#this means every parameter before / should be passed positionaly

def create_pree(name,age,*,role):
    print(name,age,role)
    # this means name can be postioned or keyword 
    #age can be positional or keyword 
    #role must be keyword only 
def mainfunction():
    num=input("please enter the number BOSS :") # remember preetesh pythons input() always reveves a string 
    evenOrOdd(int(num))
    
def evenOrOdd(num):
    if num%2 == 0 :
        print(num ," is a even number")
    else:
        print(num ," its a odd number")
        
mainfunction()