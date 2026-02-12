import random

print('ROCK PAPER SCISSOR GAME!\n')
print('Game Rules:')
print('Rock vs Paper --> Paper Wins')
print('Rock vs Scissor --> Rock Wins')
print('Paper vs Scissor --> Scissor Wins\n')

choices = {1: "Rock", 2: "Paper", 3: "Scissor"}

while True:
    print('\nEnter Your Choice:')
    print('1. Rock')
    print('2. Paper')
    print('3. Scissor')

    try:
        choice = int(input('Enter Your Choice: '))
        if choice not in choices:
            print("Invalid choice! Try again.")
            continue
    except ValueError:
        print("Please enter a number!")
        continue

    choice_name = choices[choice]
    print("User Choice is:", choice_name)

    print("Now it's computer turn...")
    comp_choice = random.randint(1, 3)
    comp_choice_name = choices[comp_choice]

    print("Computer choice is:", comp_choice_name)
    print(comp_choice_name, "VS", choice_name)

    # Game Logic
    if choice == comp_choice:
        print("<== It's a Tie ==>")

    elif (
        (choice == 1 and comp_choice == 3) or
        (choice == 2 and comp_choice == 1) or
        (choice == 3 and comp_choice == 2)
    ):
        print("<== User Wins ==>")

    else:
        print("<== Computer Wins ==>")

    answer = input("Do you want to continue
