def my_factorial(sagot):
    fact = 1
    for x in range(sagot, 0, -1):
        fact *= x
    return fact
    
def greet_me(name):
    bati = "hi " + name
    print(bati)
    
    
def box(num):
    for x in range(num+1):
        for y in range(num+1):
            if x== 0 or y==0 or x == num or y == num:
                print(y, end= " ")
            else:
                print(" ",end=" ")
        print()
        
print("output", my_factorial(13) + 5)
print("output", my_factorial(7) + 35)
print("output", my_factorial(8))
print("output", my_factorial(5))
print("output", my_factorial(21))

greet_me("Willow")
greet_me("Molly")
greet_me("Ash")
greet_me("Ganda")
greet_me("Maya")

box(5)
box(8)
                                
