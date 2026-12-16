import random
playing=True
comp=str(random.randint(0,9))

print("Lets play a game, you have to guess a number i'm thinking of between 0-9")
while playing:
    guess=(input("Take your best guess"))
    if guess==comp:
        print("You win!")
        break

    else:
        print("Thats not quite right, try again")