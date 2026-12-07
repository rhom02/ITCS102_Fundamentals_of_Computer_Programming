from activity23 import my_factorial
from activity23 import greet_me
from activity23 import box

import os

os.system('cls')

while True:
    print("SELECT AN OPTION ")
    print("1 - Factorial")
    print("2 - Greet Me")
    print("3 - Box ")
    print("4 - Exit")
    choose = int(input("Please type of your choice --> "))
    
    if choose == 1:
        os.system('cls')
        print("FACTORIAL")
        num = int(input("Enter a any number "))
        print(my_factorial(num))
        continue
        
    elif choose == 2:
        os.system
        print("GREETINGS")
        name = input("Enter a any name ")
        greet_me(name)
        continue 
        
    elif choose == 3:
        print("BOX")
        num = int(input("Enter a box size "))
        box(num)
        continue
        
    elif choose == 4:
        print("SYSTEM EXIT")
        break
        
    else:
        print("invalid choice")
        continue       
               

