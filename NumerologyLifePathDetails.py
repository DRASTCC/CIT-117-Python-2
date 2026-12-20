class Numerology:
    #Initialize
    def __init__(self, sName, sDOB):
        self.__sClientName = sName
        self.__sClientDOB = sDOB
        self.__lstSplit = self.__sClientDOB.split('/')
        self.__LifePath = self.__numReduc(self.__lstSplit)
        self.__BirthDay = self.__numReduc([self.__lstSplit[1]])
        self.__Attitude = self.__numReduc([self.__lstSplit[0], self.__lstSplit[1]])
        self.__iSoulNum, self.__iPersonalityNum, self.__iPowerNameNum = self.__nameParse(self.__sClientName)
        
    #Function to Return the Subject's name
    @property
    def Name(self):
        return self.__sClientName


    #Function to Return the Subject's Date of Birth
    @property
    def Birthdate(self):
        return self.__sClientDOB

    
    #Function to Return the computed attitude number
    @property
    def Attitude(self):
        return self.__Attitude

        
    #Function to Return the computed birthday number
    @property
    def BirthDay(self):
        return self.__BirthDay

        
    #Function to Return the computed life path number
    @property
    def LifePath(self):
        return self.__LifePath

    
    #Function to Return the computed personality number
    @property
    def Personality(self):
        return self.__iPersonalityNum


    #Function to Return the computed power name number
    @property
    def PowerName(self):
        return self.__iPowerNameNum


    #Function to Return the computed soul number
    @property
    def Soul(self):
        return self.__iSoulNum

        #Function to parse numbers and reduce them to digits    
    def __numReduc(self, nums):
        #set blank list for single digits
        self.__lstDigits = []
        #Set blank int for addition
        self.__iNewNum = 0
        #Turn each number into a list of digits
        for item in nums:
            self.__tempList = list(item)
            #Append each digit to a lstDigits
            for item in self.__tempList:
                self.__lstDigits.append(item)
        #Add each digit together
        for item in self.__lstDigits:
            self.__iNewNum += int(item)
            
        #If final number is more than one digit, repeat until one digit.
        if len(str(self.__iNewNum)) > 1:
            self.__iNewNum = self.__numReduc([str(self.__iNewNum)])

        return self.__iNewNum

        
    def __nameParse(self,sName):
        
        def __pointAssign(iScore):
            for key, value in self.__dictLetters.items():
                    if sChar in value:
                        iScore += key
            return iScore

                        
        self.__dictLetters = {1:['A','J','S'], 2:['B', 'K', 'T'], 3:['C', 'L', 'U'], 4:['D', 'M', 'V'],\
                              5:['E', 'N', 'W'], 6:['F', 'O', 'X'], 7:['G', 'P', 'Y'], 8:['H', 'Q', 'Z'],\
                              9:['I', 'R']}
        self.__lstVowels = ['A', 'E', 'I', 'O', 'U']
        self.__sParse = list(sName.upper())
        self.__iPersonalityNum = 0
        self.__iSoulNum = 0

        #Find if each char is letter or not
        for sChar in self.__sParse:
            #If Alpha
            if sChar.isalpha() == True:
                #If Vowel
                if sChar in self.__lstVowels:
                    #Add point value to running total
                    self.__iSoulNum = __pointAssign(self.__iSoulNum)
                #If Consonant add to separate running total
                else:
                    self.__iPersonalityNum = __pointAssign(self.__iPersonalityNum)
            #If Non-alpha, add to same total as consonants
            else:
                self.__iPersonalityNum += 0
                
        #send em through digit reduction before returning final number
        #Convert to strings in lists because this program is spaghetti coded, apparently, and doesn't work any other way.
        self.__iSoulNum = self.__numReduc([str(self.__iSoulNum)])
        self.__iPersonalityNum = self.__numReduc([str(self.__iPersonalityNum)])
        self.__iPowerNameNum = self.__numReduc([str(self.__iPersonalityNum), str(self.__iSoulNum)])
        
        return self.__iSoulNum, self.__iPersonalityNum, self.__iPowerNameNum


    

class LifePathDetails(Numerology):
    #Initialize
    def __init__(self, sName, sDOB):
        
        Numerology.__init__(self, sName, sDOB)
        self.__LifePathInfo = self.__getLifePathDescription()
        
    #Function for retrieving Life Path Description
    def __getLifePathDescription(self):
        PathDict = {1:"The Independent: Wants to work/think for themselves",
                    2:"The Mediator: Avoids conflict and wants love and harmony",
                    3:"The Performer: Likes music, art, and to perform or get attention",
                    4:"The Teacher/Truth-Seeker: Is meant to be a teacher or mentor and is truthful",
                    5:"The Adventurer: Likes to travel and meet others, often an extrovert",
                    6:"The Inner Child: Is meant to be a parent and/or one that is young at heart",
                    7:"The Naturalist: Enjoys nature and water and alternative life paths, open to spirituality",
                    8:"The Executive: Gravitates to money and power",
                    9:"The Humanitarian: Helps others and/or experiences pain and learns the hard way"}
        
        for key, value in PathDict.items():
            if self.LifePath == key:
                return value

    @property
    def LifePathDescription(self):
        return self.__LifePathInfo    
