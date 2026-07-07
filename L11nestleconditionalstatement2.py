#Write a program to select a ride according to your preference. 
#The ride is divided into two major categories: 1. Bike 2. Car And further, bikes and cars are divided into 2 subcategories. 
#to give the user better selection options.

choice1=input("Would you like to use a car or a bike for your ride?")
if choice1=="Bike":
    choice2=input("Would you like a bike with or without a basket?")
    if choice2=="Basket":
        print("Enjoy your bike ride with a basket")
    if choice2=="No basket":
        print("Enjoy your bike ride without a basket")
if choice1=="Car":
    choice3=input("Would you like extra space in your car?")
    if choice3=="Extra space":
        print("Enjoy your car ride with extra space")
    if choice3=="No extra space":
        print("Enjoy your car ride without extra space")


