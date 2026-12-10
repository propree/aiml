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