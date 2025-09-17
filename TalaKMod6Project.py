"""Class: 44-141 Computer Programming I
Author: Kai Tala
Description: program that encrypts and decrypts a file of passwords
Date: 20th of November

I pledge that I have completed the programming assignment independently.
I have not copied the code from a student or any source.
I have not given my code to any other student and will not share this code
with anyone under any circumstances."""


#defining function that will encrypt the passwords in the file provided
#and write that into an output file
def encrypt():
    #get user input for file names
    encryptInputFile = input("Enter file to encrypt: ")
    encryptOutputFile = input("Enter output file: ")
    
    #open chosen files for reading and writing
    readFile = open(encryptInputFile, "r")
    printFile = open(encryptOutputFile, "w")
    
    #intiialize variables
    characterList = []
    characterIndex = 0
    encryptEnd = ""
    
    #adds every character of every line to the list
    for line in readFile:
        for character in line:
            characterList.append(character)
    
    #change each character to its ascii value minus the index value
    for item in characterList:
        characterList[characterIndex] = int(ord(item)) - characterIndex
        characterIndex += 1
    
    #write each character to the end string and add periods in between
    for num in characterList:
        encryptEnd = encryptEnd + str(num) + "."
    
    #write the end string to the output file
    printFile.write(encryptEnd)
     
    #close both files
    readFile.close()
    printFile.close()
    
    #print out message to user
    print("Encrypted passwords wrote to", encryptOutputFile)


#defining function that will decrypt the passwords in the file provided
#and write that into an output file
def decrypt():
    #get user input for file names
    decryptInputFile = input("Enter file to decrypt: ")
    decryptOutputFile = input("Enter output file: ")

    #open chosen files for reading and writing
    readFile = open(decryptInputFile, "r")
    printFile = open(decryptOutputFile, "w")
    
    ##intiialize variables
    elementIndex = 0
    decryptEnd = ""
    
    #turn string into list and get rid of empty string
    for line in readFile:
        encryptedList = line.split(".")
        encryptedList.pop()
    
    #add index to each item in the list
    for element in encryptedList:
        encryptedList[elementIndex] = int(encryptedList[elementIndex]) + int(elementIndex)
        
        elementIndex += 1

    #convert each number into its ascii character and add to the end string
    for num in encryptedList:
        decryptEnd += chr(num)
    
    #write end string to output file
    printFile.write(decryptEnd)
    
    #close files
    readFile.close()
    printFile.close()
    
    #print message to the user
    print("Decrypted passwords wrote to", decryptOutputFile)
    
    



#MAIN PROGRAM
#print welcome message
print("Welcome to the password encryption program!")

#print option menu and get user choice
userChoice = input("Options:\n< e for encryption >\n< d for decryption >\n< q to exit>\n\
Select an option: ")

#start sentinel value while loop
while(userChoice != "q"):
    
    #if e was entered, call for encrypt function
    if(userChoice == "e"):
        encrypt()
    
    #if d was entered, call for decrypt function
    if(userChoice == "d"):
        decrypt()
        
        #get next user choice
    userChoice = input("Options:\n< e for encryption >\n< d for decryption >\n< q to exit>\n\
Select an option: ")
    
#print goodbye message
print("Thank you for using our program!")