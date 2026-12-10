"""
    Create, Read, Update, Delete (CRUD) operations for file handling in Python.

    with open("filename","mode") as alias:
        do everything
        alias.close()
    rest of the program

    r - read only
    w - write only
    x - Execute 
"""

###     Create     ###
with open("pokedex.txt","w") as pokedex: #Write mode will overwrite the file if it already exists and create a new file if it doesn't exist
    pokedex.write("1,pikachu,50\n")
    pokedex.write("2,charmander,32\n")
    pokedex.write("3,bulbasaur,130\n")
    pokedex.write("4,squirtle,10\n")


#pokedex.write("5,eevee,100\n") This will throw an error because the file is closed after the with statement

###     Read      ###

with open("pokedex.txt","r") as pokedex:
    DataFromFile = pokedex.readlines() #readlines() will read the file line by line and return a list of strings
    datas = pokedex.read() #read() will read the entire file and return a string

print(DataFromFile)
print(datas)



###     Update     ###
with open("pokedex.txt","w") as pokedex: #Write mode will overwrite the file if it already exists and create a new file if it doesn't exist
    row=(DataFromFile[0].split(","))
    row[1] = "raichu\n"  # Update the name
    dataToWrite = row +DataFromFile[1:] # Add the rest of the data
    joinedData = ",".join(dataToWrite) # Join the data back together
    pokedex.write(joinedData) # Write the updated data back to the file
    