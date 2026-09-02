ventes = [
 {"produit": "PC", "categorie": "Informatique", "prix": 8000, "quantite": 2},
 {"produit": "Souris", "categorie": "Accessoire", "prix": 150, "quantite": 10},
 {"produit": "Clavier", "categorie": "Accessoire", "prix": 300, "quantite": 5},
 {"produit": "PC", "categorie": "Informatique", "prix": 8000, "quantite": 1},
 {"produit": "Écran", "categorie": "Informatique", "prix": 2500, "quantite": 3}
]

somme=0
max=ventes[0]["prix"]
indice=0
obj=[]
for cle,i in enumerate(ventes):
    somme+=i["prix"]*i["quantite"]
    if cle not in ventes:
        obj[cle]={"quantite"}
    if max < i["prix"]:
        max=i["prix"]
        indice=cle
# print(somme,len(ventes))
print(ventes[indice])               

# Nombre total de ventes & Chiffre d'affaires (CA) total.
# Produit le plus cher & Quantité totale vendue.
# Chiffre d'affaires par produit & Nombre de produits par catégorie.