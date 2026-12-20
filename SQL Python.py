'''
Derek Avery
SQL and Python

1) I enjoyed the feeling I got when it was done.

2) Honestly, I struggled with the motivation to get this one done. My original experience with SQL was one that
    left a bad impression, and thus it was just not a project I was excited about. I also think that database
    work is perhaps the least interesting thing that can be done with coding, and personally find it to be tedious
    rather than rewarding in the same way that building something from scratch to do a task is rewarding.
    Additionally, I struggled with grasping exactly how the different SQL functions actually worked and how SQLite
    commands intersected with them. I had an issue with not realizing I had to pass the cursor class into functions
    as an argument or else nothing worked. I also tried for a good while to see if there was maybe a way to use
    generic placeholders to use only one statement to work with data entry, but I couldn't figure it out without
    going online, so I gave up.

    Probably the biggest thing I struggled with on this one, though, was with the fact that this assignment really
    didn't feel like I was learning anything as I was doing it. Previous assignments felt like they built on the
    material that came before in a way that this one did not. There was nothing about it that left me feeling
    like I had a deeper understanding of Python. Just this one niche package that can be used with python, and
    as a result, because I didn't learn SQL all that well, it felt more like fishing through the class material
    to find all the right pieces of the puzzle to put together, rather than writing something, trying it, learning
    something, and refining from there.

3) Decoration puts a wrapper around code for common functionality across multiple functions. In this program, I used
    a decorator for the function that pulls data from the txt files that then inserts the extracted data into the
    database. It's not super necessary, but it attaches important functions together and keeps each one clean and
    ensures that functions only need to do one thing.

4) DDL statements build a database. Theyre one-time things that define how the database is structured. DML are repeated
    queries that are run as many times as the user wants and deal with altering the data within the database.

5) I took a lucky guess that I could do the joiner in one statement and it paid off. Only had to delete one word and
    it worked. It takes the ID and name from the Employee table and then links them together with the Year and Earnings
    from the Pay table based on the employee ID. It then looks at the year of that combined record and slaps the
    earnings from the Social Security table and then that all gets saved as a tuple.

6)  a) I learned a little about SQL, I suppose. I at least understand the structure of a query a little better.
    b) I learned that the cursor thing acts like any other variable and needs to be passed into functions or else
    things break.
    
'''
import sqlite3
import csv

#decorator for putting things into the proper tables because it seemed like a good idea at the time
#maybe it doesn't actually make anything cleaner. Why would you import files and then not put them
#in the right tables?
def dataEntry(function):
    def wrapper(dataFile, table, cursor):
        lstOutput = function(dataFile, table, cursor)
        if table =="Employee":
            for item in lstOutput:
                cursor.execute(f"INSERT INTO {table} (EmployeeID, Name) VALUES ({item[0]}, '{item[1]}')")
        elif table == "SocialSecurityMin":
            for item in lstOutput:
                cursor.execute(f"INSERT INTO {table} (Year, Minimum) VALUES ({item[0]}, {item[1]})")
        elif table == "Pay":
            for item in lstOutput:
                cursor.execute(f"INSERT INTO {table} (EmployeeID, Year, Earnings) VALUES ({item[0]}, {item[1]}, {item[2]})")                
    return wrapper

@dataEntry
def getDataInput(dataFile, table, cursor):
    lstDataEntry=[]
    #read in entire file (CSV)
    with open(dataFile, "r") as file:
        #create a list of lists from each row in the CSV
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            lstDataEntry.append(row)
    return lstDataEntry


def Main():
    #Establishing connection to the database...
    dbConnection = sqlite3.connect("PythonClass.db")
    #I'm in.
    dbCursor = dbConnection.cursor()

    #Create tables if they don't already exist
    dbConnection.execute("CREATE TABLE IF NOT EXISTS Employee (EmployeeID long, Name char(30))")
    dbConnection.execute("CREATE TABLE IF NOT EXISTS Pay (EmployeeID long, Year long, Earnings long)")
    dbConnection.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin (Year long, Minimum long)")

    #Fill tables if they are empty
    dictTables = {"Employee":"Employee.txt", "Pay":"Pay.txt", "SocialSecurityMin":"SocialSecurityMinimum.txt"}
    for table, file in dictTables.items():
        dbCursor.execute(f"SELECT * FROM {table}")
        if dbCursor.fetchall() == []:
            getDataInput(file, table, dbCursor)
            dbConnection.commit()

    sStatement = "SELECT Employee.EmployeeID, Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMin.Minimum FROM Employee, Pay, SocialSecurityMin WHERE Employee.EmployeeID == Pay.EmployeeID AND Pay.Year == SocialSecurityMin.Year"
    dbCursor.execute(sStatement)
    print(f"{'Employee ID':<12} {'Name':<20} {'Year':<12} {'Earnings':<15} {'Minimum':<15}  {'Include':<7}")
    print('-'*87)
    for tupRecord in dbCursor.fetchall():
        if tupRecord[3] >= tupRecord[4]:
            sInclude = "Yes"
        else:
            sInclude = "No"
        print(f"{tupRecord[0]:<12} {tupRecord[1]:<20} {tupRecord[2]:>12} {tupRecord[3]:>15.2f} {tupRecord[4]:>15.2f}  {sInclude:<7}")
Main()
