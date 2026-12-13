# i know these are basics but most essentials 
import re


#*****split
text ="i am preetesh biswas"
result =text.split()
print(result)  #['i', 'am', 'preetesh', 'biswas']

#Syntax	           Meaning
#split()	        Splits by whitespace
#split(" ")	    Splits using spaces
#split(",")	    Splits using commas
#split("-", 1)	Splits at most once


#*******join()

words=["i","am","preetesh","biswas"]
result2 =" ".join(words)
print(result2)  #i am preetesh biswas


#Regular expressions 
text ="i am preetesh and i have 3 laptops and 2 phones"
result3 = re.search(r"\d+",text)
if result3:
    print("Found a number:", result3.start())
    

    