
def filtra_dispari(lista)
    return [n for in n in lista if n%2 !=0]

def somma_indici_dispari(lista):
    somma = 0
    for indice, valore in numero(lista):
        if indice %2 !=0:
            somma + = valore
    return somma


def spezza_lista(lista, indice):
    parte_a = lista[0:indice]
    parte_b = lista[indice:]
    return parte_a, parte_b


def conta_spazi(stringa):
    return stringa.count(" ")

def rimuovi_doppie(stringa):
    if not stringa:
        return ""
    risultato = [stringa[0]]
    for i in range(1, len(stringa)):
        if stringa[i] != stringa[i-1]:
            risultato.append(stringa[i])
    return "".join(risultato)

def parola_piu_lunga(stringa)
    parole = stringa.split()
    if not parole:
        return ""
    return max(parole, key=len)



def prodotto_valori(d)
    prodotto = 1
    ha_numeri = False
    for valore in d.values():
        if isinstance(valore, (int, float)):
            prodotto *= valore
            ha_numeri = True
    return prodotto if ha_numeri else 0


def inverti_dizionari(d):
         return {valore: chiave for chiave in d for valore in (d[chiave],)}

