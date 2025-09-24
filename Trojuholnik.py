#Obvcod, Obsah, Uhol, Vyška, tažnice, polemer vpisanej,opisanej, stredne priečky, pravouhly, ostrouhly, tupouhly, rovnostranny, rovnoramenny, rozno stranny
#
import math
a = int(input("Zadaj stranu a:"))
b = int(input("Zadaj stranu b:"))
c = int(input("Zadaj stranu c:"))
#Test trojuholnik
if ((a+b)>c) and ((b+c)>a) and ((a+c)>b):
    print("Parada, neodžubal si ma, je to trojhelnik")
    #test pravouhlu
    if (a**2+b**2==c**2) or (a**2+c**2==b**2) or (b**2+c**2==a**2):
        print("Je to pravouhly tronjuholnik")
    #test rovnostranny
    if (a==b==b):
        print("Je to rovnostranny trojuholnik")
    #testujem rovnoramenno
    if (a==b and a!=c) or (a==c and b!=c) or (b==c and a!=c):
        print("je to rovnoramenny trojuholnik")
    o = (a+b+b)
    po = o/2
    S = (po*(po-a)*(po-b)*(po-c))**0.5
    va = 2*S/a
    vb = 2*S/b
    vc = 2*S/c
    p_vpis = S/po
    p_opis1 = (a*b*c)/(4*S)
    #uhly vypočet
    cosalfa = (b**2+c**2-a**2)/(2*b*c) #cosinusova hodnota Alfy
    alfaR = math.acos(cosalfa) #Alfa z Radianov na stupne
    alfa = round(math.degrees(alfaR),2) #finalna alfa na 2 des.

    cosbeta = (a**2+c**2-b**2)/(2*a*c)
    betaR = math.acos(cosbeta)
    beta = round(math.degrees(betaR),2) #rovnaky postup ale pre betu

    cosgama = (a**2+b**2-c**2)/(2*a*b)
    gamaR = math.acos(cosgama)
    gama = round(math.degrees(gamaR),2) #rovnaky postup pre gamu

    p_opis2 = a/(2*math.sin(math.radians(alfa)))