import random
while True:
    n = random.randint(1,4)
    play = input("Play(1.Rock/2.Paper/3.Scissors):")
    play.lower()
    if play=="rock":
        if n==1:
            print("lets play again")
        elif n==2:
            print("YOU LOST...!!")
        elif n==3:
            print("YOU WON...!!")

    elif play=="paper":
        if n==1:
            print("YOU WON...!!")
        elif n==2:
            print("lets play again")
        elif n==3:
            print("YOU LOST...!")
            
    elif play=="scissors":
        if n==1:
            print("YOU LOST...!!")
        elif n==2:
            print("YOU WON...!!")
        elif n==3:
            print("lets play again")