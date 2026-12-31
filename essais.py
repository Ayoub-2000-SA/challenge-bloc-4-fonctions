#1- because when working with numbers the print() doesn't exactly work with the function,
# there must be a return after in order for the function to work
#2- 
def cubic(x):
    return x**3

assert cubic(0) == 0
#assert cubic(2) == 9
assert cubic(3) == 27
print("all good")

#3- 
def mention_de_note(x):
    if x > 20 or x < 0 :
        print("invalide") 
    elif x >= 16 :
        print("tres bien") 
    elif x>= 14 :
        print("bien") 
    elif x >= 12 :
        print("assez bien") 
    elif x >= 10 :
        print("passable") 
    else :
        print("non admis") 

mention_de_note(3)
mention_de_note(0)
mention_de_note(-1)
mention_de_note(20)
mention_de_note(15.3)
mention_de_note(13)
mention_de_note(9)
mention_de_note(21)
