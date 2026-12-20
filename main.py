import random
def game(a,comp):

    # for snake to win    
    if a=='s' and comp=='w':
        return True
    elif a=='w' and comp=='s':
        return False
    # for water to win
    elif a=='w' and comp=='g':
        return True
    elif a=='g' and comp=='w':
        return False
    # for gun to win
    elif a=='g' and comp=='s':
        return True 
    elif a=='s' and comp=='g':
        return False 
    # for draw match
    else :
        return None
print("let's start the game!")
# for computer
print("computer's turn..")
while True:
    rand_no=random.randint(1,3)
    # setting conditions for computer's choice
    if rand_no==1:
        comp='s'
    elif rand_no==2:
        comp='w'
    else:
        comp='g'
    print("your turn!")
    a=input(" select your choice!:\n 'w' for water\n 'g' for gun\n 's' for snake:").lower()
    if a=='s' or a=='w' or a=='g':

        result=game(a,comp)
    else:
            print("invalid input ! please enter again!") 
            b=input("do you want to try again?\n y for yes \n n for no:").lower()
            if b=='y':
                continue
            else:
                exit()
    if result:
        print("you win!!")
    elif result is None:
        print("draw match!")
    else:
        print("you lose!")
    b=input("do you want to try again?\n y for yes \n n for no:").lower()
    if b!='y':
        break
    




