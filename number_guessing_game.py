import random
secret_number = random.randint(1,100)
count_trys = 0


while True:
    
    count_trys += 1
    while True:
        try:
            num = int(input("Please guess the number (1-100): "))
            break
        except ValueError:
            print("Kindly enter number")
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
        print("Sorry you run out of tries")
        break

ans = input("Would you like to play again?(Y/N)").lower()
if ans == y:
    continue
else:
print("Thanks for playing my game ")    







