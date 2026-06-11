# helper.py
# Encryption and Decryption
import final
import knowledgeBase

# Get all the fruit list
encrypted_list = knowledgeBase.encryptText()

def encryption():
    import final
    print("!ENCRYPTION MODE!")

    # 1. Getting valid vocabulary
    while True:
        text = input("Enter the vocabulary(alpha): ")
        if text.isalpha():
            break
        else:
            print("Not valid input, try again")

    # 2. Getting valid shifting number
    while True:    
        shift = input("Enter the shift number(1-25): ")
        if shift.isdigit():
            shift = int(shift)
            if 0<shift<26:
                break
            else:
                print("The shift number mus be between 1 and 25")
                
        else:
            print("It must be a digit")

    # 3. Start encryption
    final.encryption = []
    for letter in text:
        get_letter = (final.alphabet.index(letter) + shift) % len(final.alphabet)
        final.encryption.append(final.alphabet[get_letter])

    print("".join(final.encryption) + " is the encryption!")

def decryption():
    import final
    import knowledgeBase
    print("You will decrypt the random text and give the right answer")

    # Updated in real time
    encrypted_list = knowledgeBase.encryptText()
    # Get the original text 
    for key, encrypted_text in zip(knowledgeBase.fruit_key,encrypted_list): 
        origin_text = key

        #print(f"\nFetched the Original Text -> {key}")

        print("-------------------------")
        print(f"The hint is {knowledgeBase.fruit_result.get(key)}")
        print("-------------------------")
    
        shift_num = final.randomNum
        result = []

        for i in range(len(encrypted_text)):
            result.append("*")

        #print(f"Your encrypted text is {encrypted_text}, shift number is {shift_num}. " +  "".join(result) + " is the the test code ")
        
        correct_count = 0 # Count the correct guessing
        hp_remove = final.hp // len(origin_text) # Calculate the HP each round to remove 

        # Now is comparing the original text and encrypted text character by character
        indx_count = 0
        for letter in origin_text:
            while True:
                user_input = input("Enter the letter: ")
                if user_input.isalpha():
                    if len(user_input) == 1:
                        break
                    else:
                        print("Only 1 Alpha character is allowed each time")
                else:
                    print("Only Alpha Character is allowed ")

            if user_input == letter:
                # Update the origin text 
                result[indx_count] = user_input
                print(f"Correct!| curr HP: {final.hp} | curr point: {final.point} | " + "".join(result))
                correct_count += 1
                final.point += 10
            else:
                final.hp -= hp_remove
                print(f"Incorrect!| curr HP: {final.hp} | curr point: {final.point} | " + "".join(result))

            indx_count += 1

        print(f"You got {correct_count} out of {len(origin_text)} right")
        # Check the health status
        if not check_health or not check_point():
            return
    
    print("You finished the game, back to the main menu")


def check_health():
    import final
    # If the HP reaches to 10, remind the user you lost the game 
    if final.hp < 0:
        print("Game Over! You lost the game")
        final.main()
    else:
        print("Keep going!")
        return True

def check_point():
    import final
    if final.point >= 100:
        print(f"Your total point {final.point}, you won the game!")
        return False
    return True



    