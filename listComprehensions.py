#[expressoins for item in iterable if conditiosn]

#create a list of squares 
squares=[x**2 for x in range(10)]
print(squares)

# this is for filtering the even numbers
even =[x for x in range(20) if x%2==0]
print(even)


#lambda functions ::::    lambda arguments:expression
add = lambda x,y:x+y
print(add(343,234))

# then study about map filter reduce same as other languages just syntax 


#pythons os and sys modules
#os provides functions to interact with the operating system
import os 

print (os.getcwd())

#sys module provides access to system specific parameters and functions
import sys
print(sys.argv)
print(sys.version)