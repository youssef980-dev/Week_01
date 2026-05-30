print("Hello My Friend,this is a number guessung game.\nChoose a number between 1 and 50")

import random
Target=random.randint(1,50)
tries=5

while tries>0:
    number=int(input("Enter Your number : "))
    
    if number==Target:
        print("Congratulation You Win")
        break
    
    
    
    elif number>Target:
        print("Sorry Your number is bigger than Target Try again")
        tries=tries-1
        print("tries :",tries)
    
    
    elif number<Target:
        print("Sorry Your number lower than Target Try again")
        tries=tries-1
        print("tries :",tries)
               



if tries==0:
           print("Game over : Target =",Target)

    

    
         
