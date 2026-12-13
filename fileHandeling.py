#open(filename ,mode)
with open ("pree.txt","r") as file:
    content =file.readlines()
    print(content)
    
with open ("pree.txt","a") as file2:
    file2.write("\n\none of my favourite songs ")
    file2.close()
    
    
with open ("pree.txt","r") as file:
    content =file.read()
    print(content)
    
#a smallllll project
with open ("pree.txt","r") as file:
    content= file.read()
    
    lines= content.splitlines()
    words= content.split()
    characters= len(content)
    
    print ("Number of lines in the file:", len(lines))
    print ("Number of words in the file:", len(words))
    print ("Number of characters in the file:", characters)
    
    
    
    
    
    #lets make one logger
    from datetime import datetime
    def log_msg(msg):
        timestamp= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open("log.txt","a")as pree:
            pree.write(f"[{timestamp}] {msg}\n")
            
    log_msg("Application started preetesh")
    log_msg("user logged in preetesh")
    log_msg("application running successfully preetesh")