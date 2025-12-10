#na vstupe je retazec z anj abecedy
#napis funkciu kde tento retazec bude ako vstup
#a vrati retazec kde male pismena budu velke a velke za male
vstup=input("napis vstup v anj")

def zmenene():
    vystup=""
    for i in range(0,len(vstup)):
        if vstup[i].islower():
            vystup+=vstup[i].upper()
        elif vstup[i].isupper():
            vystup+=vstup[i].lower()
        else:
            vystup+=vstup[i]
    return vystup
print(zmenene())