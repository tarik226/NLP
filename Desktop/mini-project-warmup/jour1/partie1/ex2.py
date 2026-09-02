salaire_horaire_input=int(input('saisiez votre salaire horaire'))
nbr_heure_input=int(input('saisiez votre nombre d\'heure travaille'))
nom_input=input('saisiez votre nom')

if(nbr_heure_input > 40):
    salaire=40*salaire_horaire_input
    salaire=salaire+(nbr_heure_input-40)*(1.5*salaire_horaire_input)
else:
    salaire=nbr_heure_input*salaire_horaire_input

print('le salaire est de {0} calcules comme salaire horiare x nombre d\'heure travaille pour les premiers 40 heures \n le reste {1} est calculee comme salaire horiare x 1.5  x nombre d\'heure travaille'.format(salaire,nbr_heure_input-40))