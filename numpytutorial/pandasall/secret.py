


import random
import string
from loguru import logger


def secret_code_language():
    
    coding = True
    while True:
        option = input("Enter Your Option c for coding dc for decoging : ")
        if option == "c":
            coding = True
        
        elif option == "dc":
            coding = False
        
        else :
            raise Exception("Enter Vallid value")
        
        you = input("Enter Your Question and quit for quit : ")
        if you == "quit":
            break
        
        ra = "".join(random.choices(string.ascii_letters,k=3))
        re = ''.join(random.choices(string.ascii_letters,k=3))
        
        message = you.split()
        
        if coding:
            for word in message:
                if (len(word) > 3):
                    letter = ra + word[1:] + word[0] + re
                
                else :
                    letter = word[::-1]
                
                print(letter,end=" ")           
            print("\n")
        
        else :
            
            for word in message:
                if len(word) > 3:
                    letter = word[-4] + word[3:-4]
                
                else :
                    letter = word[::-1]
                
                print(letter,end=" ")
            
            print("\n")


if __name__ == "__main__":
    secret_code_language()