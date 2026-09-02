L = [7, 23, 5, 23, 7, 19, 23, 12, 29] 
def CompterOccurrences(element, liste):
    exists=element in liste 
    if exists:
        count=0
        for i in liste :
            if i == element:
                count+=1
        return count


print(CompterOccurrences(7, L))