"""
Derek Aevry
Password Validator

1) Dictionaries are great for string parsing. Several exercises from last semester would have been made trivial with them,
so It was neat to have that moment of growth in being able to see that.

2) We are quickly approaching the limits of my goldfish brain's ability to memorize syntax. Up until now it was mostly like
writing out plain English, but the deeper we go into methods and more complex data structures, the more arcane parsing code
becomes, even when I am the one writing it. I found myself having to look back at a lot of the review sections to refresh my
memory about the exact way some methods are structured or spelled.

3) I created a function for input processing that handles a prompt string and an input type to determine if error checking
is necessary based on input type. I also ensured that all parsing that could be done on a single character (IE checking for
upper/lower/number/special characters as well as building a dictionary to be used later for finding duplicate characters)
was completed in a single for loop.

4)  A) Dictionaries in general is the full answer, but to be more specific, the .get() method within dictionaries was a neat
bit of condensed syntax.
    B)The general structure of working with Dictionaries is something I suspect I will still be learning well into the end
    of the semester. How and when to use key and value and which methods pertain to which is something I will need to work on.
"""


#create input function. Pass in prompt and prompt type.
def InputPrompt(sPromptDRA, sTypeDRA):
    bGoodInputDRA = False
    #set while trigger
    while bGoodInputDRA == False:
        #Ask for input
        sInputDRA = input(sPromptDRA)
        #Error check if name. Parse for numeric characters
        if sTypeDRA == "name":
            bRestartDRA = False
            for char in sInputDRA:
                if char.isalpha() == False and char != " " or char.isdigit == True:
                    print("Invalid name. Must contain only alphabetical characters or spaces")
                    bRestartDRA = True
                    break
            if bRestartDRA == False:        
                return sInputDRA
                    
        #Accept if password
        if sTypeDRA == "pw":
            bGoodInputDRA = True
            return sInputDRA
            
#create password validation function
def PassValidation(sInitialsDRA):
    bValidDRA = False
    lSpecialDRA = ["!", "@", "#", "$", "%", "^"]
    
    while bValidDRA == False:
        sPasswordDRA = InputPrompt("Enter a new password: ", "pw")
        
        #check appropriate length
        if len(sPasswordDRA) > 12 or len(sPasswordDRA) < 8:
            bLengthDRA = False
            print("Password must be between 8 and 12 characters.")
        else:
            bLengthDRA = True
            
        #check if initials are in password
        if sInitialsDRA.upper() in sPasswordDRA.upper():
            bInitialsDRA = False
            print("Password must not contain user initials.")
        else:
            bInitialsDRA = True
            
        #Check if password starts with some variation of 'pass'
        if sPasswordDRA[0:4].lower() == "pass":
            bPassDRA = False
            print("Password cannot start with Pass.")
        else:
            bPassDRA = True
            
        #For loop that checks each char for upper, lower, digit, or special. Mark true on first instance of each
        PassDictDRA = {}
        bLowerDRA = bUpperDRA = bDigitDRA = bSpecialDRA = bRepeatDRA = False
        for char in sPasswordDRA:
            if char.islower():bLowerDRA = True
            if char.isupper():bUpperDRA = True
            if char.isdigit():bDigitDRA = True
            if char in lSpecialDRA: bSpecialDRA = True
            
            #Add each char to a dictionary, increase value by one if already in dictionary
            PassDictDRA[char.upper()] = PassDictDRA.get(char.upper(), 0) + 1
            
        #Creade a dictionary containing only duplicate characters    
        PassDupeDRA = {}
        for key, value in PassDictDRA.items():
            if value > 1:
                PassDupeDRA[key] = value
        #If key in dict >1 flag and reprompt
        if bLowerDRA == False:
            print("Password must contain at least one lowercase letter.")
        if bUpperDRA == False:
            print("Password must contain at least one uppercase letter.")
        if bDigitDRA == False:
            print("Password must contain at least one number 0-9.")
        if bSpecialDRA == False:
            print("Password must contain one special character: ! @ # $ % ^")
        if PassDupeDRA != {}:
            print("These characters appear more than once:")
            for key, value in PassDupeDRA.items():
                print(f"{key}: {value} times")
        else:
            bRepeatDRA = True
        print("")
        
        #Final check
        if bLengthDRA == True and bInitialsDRA == True and bPassDRA == True and bLowerDRA == True and bUpperDRA == True and bDigitDRA == True\
           and bSpecialDRA == True and bRepeatDRA == True:
            bValidDRA = True

    print("Password is valid and ok to use.")
    
#Main
def Main():
    #Prompt for name
    sNameDRA = InputPrompt("Enter your full name (Ex. John Smith): ", "name").title()
    NameSplitDRA = sNameDRA.split(" ")
    #Parse Name input for initials and save them
    sInitialsDRA = ""
    for name in NameSplitDRA:
        sInitialsDRA += name[0]
    #Run Password entry and validation
    PassValidation(sInitialsDRA)

#Call Main()
Main()
