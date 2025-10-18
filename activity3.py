import random
class Frutquiz:
    def __init__(self):
        self.fruits={'apple':'red',
                     'banana':'yellow',
                     'watermelon' :'green',
                     'orange':'orange'}
    def quiz(self):
        while (True):
            fruit ,color =random.choice(list(self.fruits.items()))
            print("What is the color of {}".format(fruit))
            user_answer=input()
            if(user_answer.lower()==color):
                print("Correct answear")
            else:
             print("Wrong answear")
            option = int(input("enter 0 to answear again otherwisw enter 1: "))
            if (option==1):
                break
print("Welcome to fruit quiz")
fq = Frutquiz()
fq.quiz()



