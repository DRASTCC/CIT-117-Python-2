import Numerology

def getInput(sPrompt, sType, lstSpecial):
    dictMonths = {31: [1, 3, 5, 7, 8, 10, 12], 30 :[4, 6, 9, 11], 28: [2]}
    while True:
        sUserInput = input(sPrompt)
        # cannot be empty
        if sUserInput == '':
            print('Gotta enter something, dummy.')
            continue

        # ensure that birthdate will fit as mm-dd-yyyy or m-d-yyyy
        elif sType == 'DOB':
            if len(sUserInput) < 8 or len(sUserInput) > 10:
                print("Invalid format. Please enter a valid birth date.")
                continue

        # flag for checking multiple non-alpha characters in a row
        prevChar = ''
        # flag to check if name is good and can be returned
        bRestart = False
        # check each character for alpha, - and space. If not, print appropriate message.
        for char in sUserInput:
            if char not in lstSpecial and sType == 'name':
                if char.isalpha() != True:
                    print('Names must be Alphabetical only. Spaces and hyphens are allowed.')
                    bRestart = True
                    break

            elif char not in lstSpecial and sType == 'DOB':
                if char.isdigit() != True:
                    print('Date must only contain digits and hyphens, periods, or slashes.')
                    bRestart = True
                    break

            elif char in lstSpecial and (prevChar in lstSpecial or prevChar == ''):
                print("Please ensure special characters are used properly.")
                print("Multiple special characters in a row are not allowed. Entries cannot begin with special characters.")
                bRestart = True
                break
            # set current char to prevChar for next loop
            prevChar = char

        # check if split is correct format
        if sType == 'DOB' and bRestart == False:
            sPreSplit = sUserInput
            for char in lstSpecial:
                # replace any other viable special chars with / for .split to work
                sPreSplit = sPreSplit.replace(char, '/')
            lstSplit = sPreSplit.split('/')
            for i in range(len(lstSplit)):
                lstSplit[i] = int(lstSplit[i])


            # check to make sure month is 1-12. If not, start over
            if lstSplit[0] == 0 or lstSplit[0] > 12 or lstSplit[2] > 2026:
                bRestart = invalidDate()
                continue
            # if month is good, check number of days in month. If more than the correct number, restart
            else:
                for key,value in dictMonths.items():
                    if lstSplit[0] in value and lstSplit[1] > key:
                        # leapyear/day check
                        if lstSplit[0] == 2 and lstSplit[1] == 29:
                            if lstSplit[2] % 4 != 0:
                                bRestart = invalidDate()
                                break
                            else:
                                if lstSplit[2] % 100 == 0:
                                    if lstSplit[2] % 400 != 0:
                                        bRestart = invalidDate()
                                        break
                        else:
                            bRestart = invalidDate()
                            break

        
        # if for loop finishes successfully, return name or DOB
        if bRestart == False:
            if sType == 'name':
                return sUserInput
            else:
                return lstSplit

def invalidDate():
    print("Invalid date.")
    return True

def Main():
    # get Birth Name
    sName = getInput('Enter your name: ', 'name', [' ' ,'-'])
    # get DOB
    sDOB = getInput('Enter your DOB: ', 'DOB', ['/' ,'-' ,'.'])

    print(f"Client Name: {Numerology.getName()}")
    print(f"Client DOB: {Numerology.getBirthdate()}")
    print(f"Life Path: {Numerology.getLifePath()}")
    print(f"Attitude: {Numerology.getAttitude()}")
    print(f"Birthday: {Numerology.getBirthDay()}")
    print(f"Personality: {Numerology.getPersonality()}")
    print(f"Power Name: {Numerology.getPowerName()}")
    print(f"Soul: {Numerology.getSoul()}")

# call each function from numerology to get results and report each to the screen

Main()
