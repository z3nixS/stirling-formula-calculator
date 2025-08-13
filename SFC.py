import numpy as np

def FS(n): #formule de Stirling
    str=(n**n) * ((np.e)**-n)* np.sqrt(2*np.pi*n) #str-stirling
    print("l'approximation de n! est:")
    return str
    
n=int(input("veuillez saisir la valeur de n"))
print(FS(n))

def FSA(n):
    Sn=FS(n) #stirling de n
    A=(1 + 1/(12*n)) #l'amilioration
    strA= Sn*A #stirling amiliore
    return strA
    
n=int(input("veuillez saisir la valeur de n"))
print(FSA(n))
