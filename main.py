class flashcards():
    def __init__(self,word,meaning):
        self.word=word
        self.meaning=meaning
    def __str__(self):
        return self.word+' ('+self.meaning+')'
    
flash=[]
print("welcome to the flashcard application")

while True:
    word=input("enter the name you want to add to the flashcard ")
    meaning=input("enter the meaning of the word ")

    flash.append(flashcards(word,meaning))

    option=int(input("if you want to end this loop enter 1 otherwise enter 0 "))
    if(option):
        break

for a in flash:
    print(a)




    

    