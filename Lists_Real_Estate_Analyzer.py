'''
Derek Avery
Real Estate and Files

1) I always enjoy assignments that ask us to work with things we've already covered in previous
    units because it shows me where I need to focus my learning and where my weak points are.
    
2) Keeping track of the syntax for dictionaries, lists, and dictionaries within lists is quickly
    becoming a nightmare. Especially having started the assignment earlier and needing to come
    back to it later, keeping track of syntax this complex was rough.

3) I wouldn't even know what to call it, but I used the csv.reader() function to create a list out of every row
    then create a list of only the fields I need, and append the list to a list of lists, beginning with the
    second row of the csv.reader() using the next() function.

4) If my count is correct, I used 5, including one constructed in the last for loop of the Main() function.

5) A) The one main thing I learned from this assignment is in the bulk reading of files.
   B) The other thing I learned by chance is that I need a better way to remember exactly what my code does
   between sessions working on it, because even with the comments I had, I feel like once I'm out of the flow
   state, it takes me forever to actually parse what I've written.
'''

import csv
#Define getDataInput
def getDataInput():
    lstPostings=[]
    #read in entire file (CSV)
    with open("RealEstateData.csv", "r") as file:
        #create a list of lists from each row in the CSV
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            dictPostings= {'City':f'{row[1]}', 'Zip':f'{row[2]}', 'Property Type':f'{row[7]}', 'Price': float(row[8])}
            lstPostings.append(dictPostings)
    return lstPostings
           
#Define getMedian(list)
def getMedian(lstPrices):   
    #if odd:
    if len(lstPrices)%2 == 1:
        fMedian = lstPrices[(len(lstPrices)//2)]
    #if even:
    else:
        fMedian = (lstPrices[(len(lstPrices)/2)] + lstPrices[((len(lstPrices)/2)-1)]/2)

    return fMedian

def printSummary(lstSum, lstType):
    print(f"\nSummary by {lstType}:")
    for key, value in lstSum.items():
        print(f"{key}:{" "*(20 - len(key))}" + f"{value:20,.2f}")

def Main():
    #Call getData() and save as a variable
    lstPostings = getDataInput()
    #For each record:
    #extract City, Property Type, Zip, and Price and create a dict.
    #add dict to a list.
    #For dict in list:
    dictCity = {}
    dictPropType = {}
    dictZip = {}
    priceList = []
    #For each city, zip, property type, retrieve the current value for the specified key if it exists.
    #If it does not, add it, set the value to zero by default, then add the price to the running total.
    for item in lstPostings:
        #dictCity[dict[city]] = dictCity.get(dict[city], 0) + dict[price]
        dictCity[item['City']] = dictCity.get(item['City'], 0) + item['Price']
        #dictType[dict[Type]] = dictType.get(dict[Type], 0) + dict[price]
        dictPropType[item['Property Type']] = dictPropType.get(item['Property Type'], 0) + item['Price']
        #dictZip[dict[Zip]] = dictZip.get(dict[Zip], 0) + dict[price]
        dictZip[item['Zip']] = dictZip.get(item['Zip'], 0) + item['Price']
        #Add each price to new list
        priceList.append(item['Price'])
        
        
        #Each entry for each type should have only one summary
        #
    #Print out Min, max, total, average, and median valies of the price list, formatted as currency with 2 decimals
    fTotalValDRA = 0
    priceList.sort()
    fMinValDRA = min(priceList)
    fMaxValDRA = max(priceList)
    fMedianDRA = getMedian(priceList)
    for item in priceList:
        fTotalValDRA += item
    print(f"{'Minimum:':20s}" + f"$ {fMinValDRA:19,.2f}")
    print(f"{'Maximum:':20s}" + f"$ {fMaxValDRA:19,.2f}")
    print(f"{'Total:':20s}" + f"$ {fTotalValDRA:19,.2f}")
    print(f"{'Average:':20s}" + f"$ {fTotalValDRA/len(priceList):19,.2f}")
    print(f"{'Median:':20s}" + f"$ {fMedianDRA:19,.2f}")

    for key, value in {'Property Type': dictPropType, 'Zip': dictZip, 'City':dictCity}.items():
        printSummary(value, key)

Main()
