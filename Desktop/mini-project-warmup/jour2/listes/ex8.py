L = [7, 23, 5, 23, 7, 19, 23, 12, 29, 7, 5]

def CompterFrequences(L):
    obj={}
    for i in L:
        if i in obj:
            obj[i]+=1
        else:
            obj[i]=0
    return obj


print(CompterFrequences(L))