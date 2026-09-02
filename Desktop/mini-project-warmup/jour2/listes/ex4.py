# TRAVAIL À FAIRE (UTILISANT FOR , IF , APPEND() )
# Créer une liste des températures > 25.
# Créer une liste des températures ≤ 25.
# Créer une liste des températures comprises entre 20 et 30 inclus (remarque : 20 <= temp <= 30 ).
# Compter le nombre de températures supérieures à 30.,


temperatures = [18, 25, 31, 14, 27, 35, 22, 19, 30, 12, 28]

temp_over_25=[]
temp_under_25=[]
temp_betw_25_30=[]

for i in temperatures:
    if i < 25:
        temp_under_25.append(i)
    elif i >25:
        temp_over_25.append(i)
    elif 25<=i and i<=30:
        temp_betw_25_30.append(i)

# print(temp_over_25,'|',temp_under_25,'|',temp_betw_25_30)

over_30=filter(lambda x :x>30,temperatures)
print(list(over_30))