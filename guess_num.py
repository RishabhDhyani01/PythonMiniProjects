import random as r
number = r.randint(1,100)
while True:
    userChoice = input("guess the number or Quit : ")
    if(userChoice == "Quit"):
        break

    userChoice = int(userChoice)

    if(userChoice == number):
        print("Success : Correct Guess!!")
        break    

    if(userChoice > number):
        print("Your guess is big. Take a smaller guess....")  

    else:
        print("Your guess is small. Take a bigger guess...."    )    

print("--------GAME OVER--------")    
