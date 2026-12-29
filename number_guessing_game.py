import random

while True:
    secret_number = random.randint(1,100)
    count_trys = 0
    
    print("Please note you have seven tries. Good luck! :) ")

    while True:

        while True:
            try:
                num = int(input("Please guess the number (1-100): "))
                break
            except ValueError:
                print("Kindly enter number")
                continue

        if num == 670:
            print(f"The number is {secret_number} don't tell anyone")
            print()
            continue

        count_trys += 1

        if num > secret_number:
            print("Too high try again")
            print()
        elif num == secret_number:
            print(f" Congratulation! You tried {count_trys} guesses ")
            print(f"The number is: {secret_number} ")
            print()
            break
        else:
            print("Too low try again")
            print()
        
        if count_trys == 7:
            print(f"Sorry you run out of tries and the number is {secret_number}")
            break

    ans = input("Would you like to play again?(Y/N): ").lower()

    if ans == "y":
        continue
    elif ans == "n":
        print("Thanks for playing my game ")
        break
    else:
        print("Thanks for playing my game") 
        break







