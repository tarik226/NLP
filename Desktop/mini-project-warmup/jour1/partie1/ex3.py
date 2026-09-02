# Elle a moins de 18 ans : l'entrée est refusée ;
# • Elle a entre 18 et 25 ans : l'entrée est gratuite ;
# • Elle a plus de 25 ans : l'entrée est autorisée uniquement si elle est membre du club ou 
# accompagnée d'un membre.

age_entree=int(input('entrez votre age '))
membre_entree=input('est tu un membre du club (y/n)')
accompagne_entree=input('est tu accompagne d\'un membre du club (y/n)')

if(age_entree<18):
    print('access refuse')
elif(18<age_entree<25):
    print('l\'entree est gratuite')
elif(membre_entree == 'y' or accompagne_entree == 'y'):
    print('entree autorise')
