numbers=[1,2,3,4,5]
fruits=["kiwi","apple","ber","cherry"]

mixed=[1,"kiwi",True]

print(numbers[2])
print(fruits[3])
print(fruits[-1]) #in python -1 means it will go backwards from 0th index


#to add something 
fruits.append("orange") 
fruits.insert(1,"grapes")
print(fruits)

fruits.remove("apple")
print(fruits)

del fruits[0]
print(fruits)


#sets
numbers ={1,2,3,4,5} # if its key value pair then its dictionary 
#creating set
a={1,2,3}
empty =set() # for the creating of an empty set
# lets do a basic excercise 

person={"name":"Bob","age":99,"grade":"A","extras":"nothing"}
print(person)

#add a new key value pair
person["address"]="123 kurla mumbai"

#lets update the age of mrrr
person["age"]=24
person["grade"]="-F" #:)

#lets remove a grid :sorriee
if "extras" in person:
    del person["extras"]

print(person)



#lets raise our difficulty bar a little 
# lets make one word frequency counter 

print("**************************** WORD COUNTER **************************** ")

sentence=input("please enter the sentence ")
 
 #first lets split the sentence into words
words= sentence.split();

#initilize dictionary 
word_count_dict={}

#lets count the freq
for word in words:
    word= word.lower();
    if word in word_count_dict:
        word_count_dict[word]+=1
    else:
        word_count_dict[word]=1
    

print("yeahh the freq's are : ",word_count_dict)
    
    
    
    
    
pree=["A","B","B","C","D","E","A"]
empty_set= set();
lenght =len(pree)


for i in reversed(pree):
    empty_set.add(i)
    
    
print("the unique elements are : ",empty_set)

#but keep in mnid that sets are unordered so the order of the elements will not be preserve smjhe