#1- because when working with numbers the print() doesn't exactly work with the function,
# there must be a return after in order for the function to work
#2- 
def cubic(x):
    return x**3

assert cubic(0) == 0
assert cubic(2) == 8 
assert cubic(3) == 27
print("all good")

#3- 
def mention_de_note(x):
    if x > 20 or x < 0 :
        return "invalide" 
    elif x >= 16 :
        return "tres bien" 
    elif x>= 14 :
        return "bien" 
    elif x >= 12 :
        return "assez bien" 
    elif x >= 10 :
        return "passable"
    else :
        return "non admis"



print(mention_de_note(3))
print(mention_de_note(0))
print(mention_de_note(-1))
print(mention_de_note(20))
print(mention_de_note(15.3))
print(mention_de_note(13))
print(mention_de_note(9))
print(mention_de_note(21))


