#Integers and floats
age =1
height=1.5
 #String 
name ="pakhi"
greeting= "hello, " + name  

#List and tuples
numbers=[1,2,3,4,5]
names=["Bittu","Aayush"]
coordinates=(10,20)

#Dictionaries
person={"name":"Pakhi","age":1}

#booleans
is_student=False
if is_student:
    print("You are a student")
else:
    print("You are not a student")
    
for i in range(10):
    if i==5:
        print("Halfway there pree!")
        continue
    #print(i)
    
#prime number 
num= int(input("Enter a number BOss :  "))



if num>1:
    for i in range(2,num-1):
      if(num%i==0):
          print(num , "its not a prinme Number Boss ")
          print("The factors are : ",i,"and",num//i)
          break
    else:
        print(num,"yeahh its a prime bnumber Boss")
        
        
#lets make a dumb calculateor like a friendship calculator 
print("***************--**-*-Welcome to Friendship Calculator-**-*-***************");
friend1=input("Enter the first friend's name: ").strip(); 
friend2=input("Enter the second firend's name: ").strip();
combined_names=(friend1+friend2).lower();
friendShip_score=sum(ord(character)for character in combined_names)
friendship_percentage=friendShip_score%101

print(f"the friendship score between {friend1} and {friend2} is:{friendship_percentage}%");
print("all rights reserved to Preetesh Biswas")