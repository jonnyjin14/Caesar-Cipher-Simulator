import random
import helper
import knowledgeBase

hp = 100
point = 0
alphabet = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
get_letter = 0
encryption = []
randomNum = random.randint(1,5)


def main():
    playgame()

    # Game Logic
def playgame():   

    global hp, point
    hp,point = 100, 0

    while True:
        print("\n---------------------------------")
        print("Welcome to the Caesar Cipher Simulator")
        print(f"Current Status -> HP: {hp} | Points: {point}")
        print("There are three sections")
        print("You have to pass 3 games to reach the goal. You have to reach 100 points to pass the game")
        print("\n---------------------------------")
        
        choice = input("Please Enter the mode you wanted to use: ")
        print("##############")

        match choice:
            case "1":
                while True:
                    helper.encryption()
                    selection = input("Try another one? y/n").lower()
                    if selection != "y":
                        print("Cool")
                        break
            case "2":
                print("!!!" + "DECRYPTION" + "!!!")
                helper.decryption()
            case "3":
                print("See you next time! Goodbye")
                break
            case _:
                print("That's not an option, try again.")

if __name__ == '__main__':
    main()

