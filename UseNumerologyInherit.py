import datetime as dt
import NumerologyLifePathDetails as N

def getInput(sPrompt, sType, lstSpecial):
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
            # Check for alpha if call type is name
            if char not in lstSpecial and sType == 'name':
                if char.isalpha() != True:
                    bRestart = invalidDate("Names must be Alphabetical only. Spaces and hyphens are allowed.")
                    break
            # Check for digit if call type is DOB
            elif char not in lstSpecial and sType == 'DOB':
                if char.isdigit() != True:
                    bRestart = invalidDate("Date must only contain digits and hyphens, periods, or slashes.")
                    break
            # Check for multiple special characters in a row or a beginning special char
            # Ban users who trigger this
            elif char in lstSpecial and (prevChar in lstSpecial or prevChar == ''):
                bRestart = invalidDate("Please ensure special characters are used properly.\nMultiple special characters in a row are not allowed. Entries cannot begin with special characters.")
                break
            # set current char to prevChar for next loop
            prevChar = char

        # check if split is correct format
        if sType == 'DOB' and bRestart == False:
            sPreSplit = sUserInput
            for char in lstSpecial:
                # replace any other viable special chars with / for .split to work
                sPreSplit = sPreSplit.replace(char, '/')

            try:
                 dt.datetime.strptime(sPreSplit,"%m/%d/%Y")
            except ValueError:
                bRestart = invalidDate("Invalid Date")
                continue

        
        # if for loop finishes successfully, return name or DOB
        if bRestart == False:
            if sType == 'name':
                return sUserInput
            else:
                return sPreSplit
            
# Print Error Message and return true to trigger reprompt
def invalidDate(sPrompt):
    print(sPrompt)
    return True

def Main():
    # get Birth Name
    sName = getInput('Enter your name: ', 'name', [' ' ,'-'])
    # get DOB
    sDOB = getInput('Enter your DOB: ', 'DOB', ['/' ,'-' ,'.'])

    # Final Printout
    newClient = N.LifePathDetails(sName, sDOB)
    print(f"Client Name: {newClient.Name}")
    print(f"Client DOB: {newClient.Birthdate}")
    print(f"Life Path Number:      {newClient.LifePath}")
    print(f"Birthday Number:       {newClient.BirthDay}")
    print(f"Attitude Number:       {newClient.Attitude}")
    print(f"Soul Number:           {newClient.Soul}")
    print(f"Personality Number:    {newClient.Personality}")
    print(f"Power Name Number:     {newClient.PowerName}")
    print(f"\nLife Path description: {newClient.LifePathDescription}")

#call main
Main()

