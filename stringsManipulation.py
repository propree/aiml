# i know these are basics but most essentials 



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
print(result2)