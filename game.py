import random 
g=['Rock','Scissors','Paper']

c_point, u_point = 0, 0
while True:
    print("""
    1. Rock
    2. Scissors
    3. Paper
    """)

    ch=int(input("Enter the choice: "))
    b_ch=random.choice(g)


    if ch==1:
        print("You chose Rock and Computer chose ",b_ch)
        
        if b_ch=='Rock':
            print("Tie")
        elif b_ch=='Scissors':
            print("You Won")
            u_point+=1
        else:
            print("You Lose")
            c_point+=1

    elif ch==2:
        print("You chose Scissors and Computer chose ",b_ch)
        if b_ch=='Rock':
            print("You Lose")
            c_point+=1
        elif b_ch=='Scissors':
            print("Tie")
        else:
            print("You Won")
            u_point+=1

    elif ch==3:
        print("You chose Paper and Computer chose ",b_ch)

        if b_ch=='Rock':
            print("You Won")
            u_point+=1
        elif b_ch=='Scissors':
            print("You Lose")
            c_point+=1
        else:
            print("Tie")
    else:
        print("Invalid Choice")
    print('Your points: ', u_point)
    print('Computer Points: ', c_point)
    print("----------------------------------------------------------------")
    print("")

    if (u_point==3):
        print('You Won')
        break
    elif (c_point==3):
        print('You r a LOSERrrrrrrr BROOO')
        break
    else:
        continue
