'''
Derek Avery
Planetary Weights Dictionary

1) Working with new material is always good experience. I will never complain about that.

2) Except I am gonna complain about it. This one was rough, and I think I made it harder on myself
    by saving user weights as nested dictionaries. It took me forever to figure out how to call
    them properly. This project also had a whole lot of minutiae that, because of the way I chose
    build it, got increasingly difficult to spot issues with. I had trouble with forgetting a return
    statement, with the program allowing me to use the same name twice, as well as several other
    things that took me years to figure out. By far the worst, though, was trying to declare
    dictPlanetHistory as an empty dictionary in the event of a FileNotFoundError, but no matter what
    I did, it just seemed to skip right past that step and continued to give me an error saying that
    it didn't exist until I moved it to be declared above the file opening. I still have no clue why
    that one thing broke it. I just know it seems to work fine once I moved that declaration.

3) a) Pickling, I guess? In all honesty I'm not super sure I fully understand it still, though, and because the syntax is really
    only used once or twice in a given program, it's something I foresee struggling to remember in the future.
   b) I definitely have a much better understanding about dictionaries than I did when I started this. The syntaxt for nested
    dictionaries especially was a learing experience.
'''


import pickle


def input_prompt(sMessageDRA, sTypeDRA):
    while True:
        bGoodInputDRA = True
        sInputDRA = input(sMessageDRA)
        if sTypeDRA == "hist":
            try:
                sInputDRA = sInputDRA.upper()
                if sInputDRA != 'Y' and sInputDRA != 'N':
                    print("Incorrect input.")
                else:
                    return sInputDRA
            except:
                print("Invalid input. Please enter Y or N.")

        elif sTypeDRA == "name":
            for sChar in sInputDRA:
                if sChar.isalpha() != True and sChar != " ":
                    print("Please ender a name using only alphabetical characters and spaces")
                    bGoodInputDRA = False
                    break
            if bGoodInputDRA == True:
                return sInputDRA

        elif sTypeDRA == "weight":
            try:
                fWeightDRA = float(sInputDRA)
            except:
                print("Please enter a valid weight.")
                bGoodInputDRA = False
            if bGoodInputDRA == True:
                return fWeightDRA


def Main():
    # create dictionary to save planets and their conversion factors.
    dictPlanetConv = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Our Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066}
    # declare new dictionary to save weights
    dictPersonWeights = {}
    dictPlanetHistory = {}
    userNames = []
    # Open pickling file that stored previous values
    eof = False
    FNFError = False
    # try/except if file does not exist
    try:
        with open('daPlanetaryWeights.db', 'rb') as unPickle:
            # transfer contents of .db into dict called dictPlanetHistory
            while not eof:
                try:
                    dictPlanetHistory = pickle.load(unPickle)
                except EOFError:
                    eof = True
    except FileNotFoundError:
        FNFError = True
        pass
    # Prompt User if they would like to see history (Y/y or N/n)
    sHistoryDRA = input_prompt("Would you like to view previous weights entered? (Y/N): ", "hist")
    if FNFError == True and sHistoryDRA == 'Y':
        print("File Not Found. It will be created.")

    # print out history to screen if y
    for key in dictPlanetHistory:
        userNames.append(key.upper())
        if sHistoryDRA == "Y":
            print(f"{key}, here are your weights on our Solar System's planets:")
            for planet in dictPlanetHistory[key]:
                print(f"Weight on {planet}:{(8-len(planet))*' '}{dictPlanetHistory[key][planet]:> 10,.2f}")
    # Start loop that ends when entered name is ""
    sNameDRA = 1

    while sNameDRA != "":
        # prompt user to enter name
        sNameDRA = input_prompt("Please Enter your name. (Enter a blank name to quit): ", "name").capitalize()
        if sNameDRA == "":
            break
        # check if exists in dictPlanetHistory with .lower() or .upper()
        if sNameDRA.upper() in userNames:
            print("Name already exists. Please choose another.")
            continue
        userNames.append(sNameDRA.upper())
        # prompt for Earth Weight.
        fWeightDRA = input_prompt("How much do you weigh? ", "weight")

        # for each planet, calculate new weight using earth weight and surface gravity conversion
        print(f"{sNameDRA}, here are your weights on our Solar System's planets:")
        for key, value in dictPlanetConv.items():
            fPersonWeightDRA = fWeightDRA * value
            print(f"Weight on {key}:{(8-len(key))*' '} {fPersonWeightDRA:> 10,.2f}")
            # add each planet and the new weight to dictPersonWeights
            dictPersonWeights[key] = fPersonWeightDRA
        # add name and dictPersonWeights to history dictionary dictPlanetHistory
        dictPlanetHistory[sNameDRA] = dictPersonWeights

    # pickle output before main() ends
    with open('daPlanetaryWeights.db', 'wb') as outputFile:
        pickle.dump(dictPlanetHistory, outputFile)

    print("\nExiting Program. Goodbye.")

Main()
