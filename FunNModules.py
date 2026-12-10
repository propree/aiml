print("its funandmodules.py")
#python supporrs positional onnly and keyword only parameters

def create_user(name,age,role="user"):
    print(name,age,role)
    
#postional only parameters :- its like cpp and java
create_user("preetesh",1,role="admin") #this is valid 
#create_user("admin","preetesh",1) # this one is invalid #


#keyword only parameters :- its like python's * syntax you can send it in any order 
create_user(role="admin",name="preetesh",age=1);