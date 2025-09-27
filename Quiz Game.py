import time

print("Starting game at", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))

def countdown(seconds):
    while seconds > 0:
        print(f"⏳ Starting in {seconds}...", end="\r")
        time.sleep(1)
        seconds -= 1
    print("\n🎮 Go!\n")

name = input("What is your name: ").capitalize()
age = int(input("How old are you: "))

print(f"Hello {name}, how about we play a game.")
game = input("Would you like to partake in the game to know what you could score? (yes/no): ").lower()


while True:
    score_tracker = 0
    
    if game in ("yes", "y"):
        print("\nGet ready! The game will begin....")
        countdown(5)
        
        
        print("Question 1: What is the capital of France? ")
        ansa_1 = input("> ").capitalize()
        if ansa_1 == "Paris":
            score_tracker += 5
            print(ansa_1)
        else:
            score_tracker -= 5
        print("On to the next question.")
        time.sleep(2)
            
        print("\nWhat is 12 x 8: ")
        ansa_2 = int(input("> "))
        if ansa_2 == 96:
            score_tracker += 5
            print(ansa_2)
        else:
            score_tracker -= 5
        print("On to the next question.")
        time.sleep(2)
        
        print("\nWhat planet is known as the 'Red Planet'? ")
        ansa_3 = input("> ").capitalize()
        if ansa_3 == "Mars":
            score_tracker += 5
            print(ansa_3)
        else:
            score_tracker -= 5
        print("On to the next question.")
        time.sleep(2)
        
        print("\nWhich keyword is used to define a function in Python.")
        ansa_4 = input("> ").capitalize()
        if ansa_4 == "Def":
            score_tracker += 5
            print(ansa_4)
        else:
            score_tracker -= 5
        print("On to the next question.")
        time.sleep(2)
        
        print("\nWhich animal is known as the 'king of the jungle: '")
        ansa_5 = input("> ").capitalize()
        if ansa_5 == "Lion":
            score_tracker += 5
            print(ansa_5)
        else:
            score_tracker -= 5
        time.sleep(1)
            
        print("\nHere is what you scored in this game: ")
        time.sleep(1)
        print(score_tracker)
        
        cont = input("Do you want to play again (yes/no)? ").lower()
        if cont not in ("yes", "y"):
            break
        
    else:
        print("Great, have a lovely day.")
        break