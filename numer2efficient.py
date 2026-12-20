'''
Derek Avery
Numerology Classes

1) Great googly moogley, this one was tough. Took a lot of sitting and thinking rather than actively coding to
    actually plan out what needed to be done in each function and make certain it was efficient.

2) This time, I actually struggled with recalling some of the older material that we haven't used in a while. Little
    things like whether or not functions could be called recursively, or how to call items in a list in a dictionary.
    I also fiddled around at one point with trying to incorporate Lambda functions in where I thought they might be
    appropriate, only to discover that I really, truly do not understand the syntax for them or how to use them
    effectively. Likewise, I tried to incorporate decorators initially, but found that they didn't seem to fit in the
    way that I understand their function. I also puzzled out the entirety of how to check for a valid date (including
    leap year calculation), refactored it down to about 17 lines of code, and then remembered that datetime exists and
    was able to do it more effectively in only 4 lines with a try/except block after a little trial and error.

3) Planetary Weights 2: Electric Boogaloo could probably be pretty effectively reworked with classes, as could the Real
    Extate Analyzer, though I would only really consider doing so with the Real Estate project. Considering how much work
    went into this one, I imagine it would be quite a pain to refactor it, but it could be much more robust with the added
    functionality of class functions. It could be retooled into something for a real estate agent to actually use and list homes.
    Private variables and functions could black box how calculations are made and prevent users from altering prices as they see
    fit, etc.

4) a)I learned that using variables in classes is tedious as hell having to write self.__ in front of everything, and as an
    extension of that, that nested functions within class functions do not need the self parameter passed to them.

   b) That I genuinely, truly do not understand decorators or Lambdas. In hindsight, a smaller assignment focused on them might
   have been a good way to get a better handle on them.
'''

import datetime as dt
import Numerology as N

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
    newClient = N.Numerology(sName, sDOB)
    print(f"Client Name: {newClient.getName()}")
    print(f"Client DOB: {newClient.getBirthdate()}")
    print(f"Life Path Number:      {newClient.getLifePath()}")
    print(f"Birthday Number:       {newClient.getBirthDay()}")
    print(f"Attitude Number:       {newClient.getAttitude()}")
    print(f"Soul Number:           {newClient.getSoul()}")
    print(f"Personality Number:    {newClient.getPersonality()}")
    print(f"Power Name Number:     {newClient.getPowerName()}")

#call main
Main()
