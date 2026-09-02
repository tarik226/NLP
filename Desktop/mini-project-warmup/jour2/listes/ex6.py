# L = [10, 20, 30, 40, 50]
# rechercheElement(30, L) # Retourne: 2
# rechercheElement(100, L) # Retourne: False

def rechercheElement(cherche,liste):
    for index,element in enumerate(liste):
        if element == cherche:
            return index
    else :
        return 'False'
        


L = [10, 20, 30, 40, 50]
print(rechercheElement(50,L))