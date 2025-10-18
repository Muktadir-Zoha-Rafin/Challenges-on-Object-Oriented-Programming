class flashcard:
    def __init__(self,word,meaning):
        self.word =word
        self.meaning =meaning
    def __str__(self):
        return self.word + '('+self.meaning+') '
flash=[]
print("Welcome to flashcard application")

while(True):
    word = input("enter the neme you want to add to flashcard: ")
    meaning = input("enter the meaning of your name : ")
    flash.append(flashcard(word,meaning))
    option = int(input("enter 0 , to another flashcard otherwise enter 1 : "))
    if(option==1):
        break

print("\nYour Flashcards are ")
for i in flash:
    print(">",i)