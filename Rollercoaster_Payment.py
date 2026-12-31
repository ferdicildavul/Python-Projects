print("Welcome to the rollercoaster!")
height=int(input("What is your height in cm? "))
bill=0
if height > 120:
    print("You can ride the rollercoaster!")
    age=int(input("How old are you? "))
    if age < 12:
        bill=5
        print("Child tickets are $5.")
    elif age >=12 and age < 18:
        bill=7
        print("Young tickets are $7.")
    else:
        bill=12
        print("Adult tickets are $12.")
    wants_photos= input("Do you want photos? Please type y for yes or n for no! ")
    if wants_photos == "y":
        bill+=3
    print(f"Your total bill is ${bill}.")
else:
    print("Sorry, you can not ride the rollercoaster!")