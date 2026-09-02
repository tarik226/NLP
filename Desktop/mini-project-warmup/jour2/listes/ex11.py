nombres = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

carre=[x**2 for x in nombres]
print(carre)
paire=[x for x in nombres if x %2 ==0]
print(paire)
over_5=[x for x in nombres if x > 5]
print(over_5)
