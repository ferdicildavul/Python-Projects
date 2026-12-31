print("Welcome to Pizza Deliveries!")
price=0
size_a = input("What size pizza do you want? S, M, or L: ")
size = size_a.upper()
pepperoni_a = input("Do you want pepperoni on your pizza? Y or N: ")
pepperoni = pepperoni_a.upper()
extra_cheese_a = input("Do you want extra cheese? Y or N: ")
extra_cheese = extra_cheese_a.upper()
if size == "S":
    price+=15
    if pepperoni == "Y":
        price+=2
    if extra_cheese== "Y":
        price+=1
elif size== "M":
    price+=20
    if pepperoni == "Y":
        price+=3
    if extra_cheese== "Y":
        price+=1
elif size== "L":
    price+=25
    if pepperoni == "Y":
        price+=3
    if extra_cheese== "Y":
        price+=1
print(f"Your total bill is ${price}.")   
    
