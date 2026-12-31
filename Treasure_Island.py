
print("Welcome to Treasure Island. Your mission is to find the treasure.")
way=input("Which way do you want to go? Type left or right.\n")
if way != "left":
    print("Fall into a hole. Game over!!!")
else:
    swim=input("Do you want to swim or wait? Type swim or wait.\n ")
    if swim != "wait":
        print("Attacked by trout. Game over!!!")
    else:
        which_door=input("Which door you will choose? Type red, yellow or blue.\n " )  
        if which_door == "red":
            print("Burned by fire. Game over!!!")
        elif which_door == "yellow":
            print("You Win!!!")
        elif which_door == "blue":
            print("Eaten by beasts. Game over!!!")
        else:
            print("GAME OVER!!!")  
input("\nPress Enter to exit the game.")