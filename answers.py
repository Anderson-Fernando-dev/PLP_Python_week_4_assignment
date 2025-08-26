# QUESTION 1
with open('content.txt','r', encoding = 'utf-8') as content:
    readContent = content.read()

with open('newFile.txt','w',encoding = 'utf-8') as newFile:
    newFile.write(readContent+" nice to meet you...") # concatenates the new content


# QUESTION 2
try:
    file= input("Insert file name: ")
    readFile = open(file, 'r', encoding ='utf-8')
    newContent = readFile.read()
    print(f"{newContent}")
    readFile.close()
except FileNotFoundError:
    print("Name file incorrect or not fount...")




