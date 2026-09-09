import random

#setup and variable creation
print("welcome to my quickly built slot machine! \n $5 per run...")
icons = ["🍕", "🥩", "🍣", "🚑", "❤️", "🕌", "🗼", "🔥", "👾", "👻", "💩", "👺"]
slots = []
runs = int(input("How much money would you like to put in: $"))
ogruns = runs
spent = 0
spins = 0
check = True

#main logic
while runs > 0:
    #choosing random ten slots
    for i in range(10):
        a = random.choice(icons)
        slots.append(a)
    #printing slots
    print(slots)
    #checking slots logic
    for i, slot in enumerate(slots):
        if check == False:
            slot = "0"
        if slot == slots[0]:
            check = True
        else:
            check = False
    #end logic
    if check == True:
        spent += 5
        spins += 1
        print(f"Congratulations! You win...nothing! You lost ${spent}! and you spun the machine {spins} times!")
        print("Come back again soon!")
        runs = 0
    else:
        spent += 5
        spins += 1
        runs -= 5
        check = True
    slots.clear()
if runs <= 0 and check == False:
    print(f"you ran out of money...you lost ${spent}")